from flask import Flask, request, render_template_string, send_from_directory
from pathlib import Path
from collections import Counter
import csv, io, json, re, torch
from torch import nn

ROOT = Path(__file__).resolve().parent.parent
M = ROOT / 'Module 4'
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024

def read_json(name):
    return json.loads((M / name).read_text())

config = read_json('models/model_config.json')
vocab = read_json('models/event_vocabulary.json')
checkpoint = torch.load(M/'models/deeplog_baseline.pth', map_location='cpu', weights_only=True)
base_vocab = checkpoint['event_to_id']
class DeepLog(nn.Module):
    def __init__(self, n):
        super().__init__()
        self.embedding = nn.Embedding(n+1,64,padding_idx=0)
        self.lstm = nn.LSTM(64,64,2,batch_first=True)
        self.fc = nn.Linear(64,n+1)
    def forward(self,x):
        return self.fc(self.lstm(self.embedding(x))[0][:,-1,:])
base = DeepLog(17); base.load_state_dict(checkpoint['model_state_dict']); base.eval()
improved = DeepLog(29); improved.load_state_dict(torch.load(M/'models/logsentry_model.pth',map_location='cpu',weights_only=True)); improved.eval()
torch.set_num_threads(2)
W = config['window_size']

def analyze(stream):
    reader = csv.DictReader(stream)
    if not {'BlockId','Features'}.issubset(reader.fieldnames or []):
        raise ValueError('Use Event_traces.csv with BlockId and Features columns.')
    counts, labels, novel = Counter(), Counter(), Counter()
    blocks = flagged = tp = fp = fn = 0
    stats = [[0,0,0],[0,0,0]]
    windows = []
    def flush():
        if not windows: return
        with torch.inference_mode():
            for j,(model,mapping) in enumerate([(base,base_vocab),(improved,vocab)]):
                x = torch.tensor([[mapping[e] for e in w[:-1]] for w in windows])
                y = torch.tensor([mapping[w[-1]] for w in windows])
                p = model(x)
                stats[j][0] += len(y)
                stats[j][1] += int((p.argmax(1)==y).sum())
                stats[j][2] += int((p.topk(5,dim=1).indices==y[:,None]).any(1).sum())
        windows.clear()
    for row in reader:
        raw = (row.get('Features') or '').strip()
        if not re.fullmatch(r'\[\s*E\d+(?:\s*,\s*E\d+)*\s*\]',raw):
            raise ValueError(f'Invalid Features at CSV line {reader.line_num}.')
        seq = re.findall(r'E\d+',raw)
        blocks += 1; counts.update(seq)
        label = (row.get('Label') or '').strip().lower()
        label = {'success':'Normal','normal':'Normal','fail':'Failed','anomaly':'Failed'}.get(label,'Unlabelled')
        labels[label]+=1
        new = [e for e in seq if e not in base_vocab]; novel.update(new)
        flagged += bool(new)
        tp += bool(new) and label=='Failed'; fp += bool(new) and label=='Normal'; fn += not new and label=='Failed'
        for i in range(len(seq)-W):
            w=seq[i:i+W+1]
            if all(e in base_vocab and e in vocab for e in w):
                windows.append(w)
                if len(windows)>=512: flush()
        if blocks>=2000: break
    flush()
    if not blocks: raise ValueError('No data rows found.')
    return dict(blocks=blocks,counts=counts.most_common(),labels=dict(labels),novel=novel.most_common(),flagged=flagged,tp=tp,fp=fp,fn=fn,tn=labels["Normal"]-fp,f1=2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None,stats=stats,unknown=sum(n for e,n in novel.items() if e not in vocab),precision=tp/(tp+fp) if tp+fp else None,recall=tp/(tp+fn) if tp+fn else None)

@app.route('/graphs/<name>')
def graph(name): return send_from_directory(M/'graphs',name)

@app.errorhandler(413)
def too_large(error):
    return '<h1>File too large</h1><p>Upload a CSV smaller than 100 MiB, preferably a 2,000-block subset.</p><a href="/">Return to dashboard</a>', 413

@app.route('/',methods=['GET','POST'])
def home():
    result=None; error=None
    if request.method=='POST':
        try:
            f=request.files.get('logs')
            if not f or not f.filename.lower().endswith('.csv'): raise ValueError('Choose a CSV file.')
            result=analyze(io.TextIOWrapper(f.stream,encoding='utf-8-sig',newline=''))
        except (ValueError,UnicodeError,csv.Error) as e: error=str(e)
    reports={p.stem:json.loads(p.read_text()) for p in sorted((M/'Results').glob('*.json'))}
    return render_template_string(PAGE,result=result,error=error,reports=reports,graphs=sorted(p.name for p in (M/'graphs').glob('*.png')))

PAGE='''<!doctype html><html><head><meta charset="utf-8"><title>LogSENTRY</title><style>
body{font:16px system-ui;background:#eef2f6;color:#172b42;margin:0}header{background:#142c46;color:white;padding:28px 6%}main{max-width:1100px;margin:24px auto;padding:0 16px}section{background:white;padding:22px;margin:18px 0;border-radius:12px}h1,h2{margin-top:0}button{background:#176b79;color:white;border:0;padding:12px;border-radius:6px}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:9px;border-bottom:1px solid #ddd}img{width:100%}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}pre{white-space:pre-wrap}small{color:#53677a}progress{width:55%;accent-color:#176b79}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}.metric{background:#edf5f8;padding:16px;border-radius:10px}.metric b{display:block;font-size:28px}.matrix td{text-align:center;background:#edf5f8}.matrix th{text-align:center}summary{cursor:pointer;padding:8px}button{cursor:pointer}a{color:#176b79}@media print{form,button{display:none}}</style></head><body><header><h1>LogSENTRY</h1>Log-based anomaly detection · Team 28 · Module 5</header><main>
<section><h2>Analyze event traces</h2><p>Both trained models loaded on CPU. Upload preprocessed Event_traces.csv. First 2,000 blocks only per upload; raw logs are not supported.</p><form method="post" enctype="multipart/form-data"><input type="file" name="logs" accept=".csv" required><button>Analyze</button></form>{% if error %}<p role="alert">{{error}}</p>{% endif %}</section>
{% if result %}<section><h2>Uploaded data results</h2><div class="cards">{% for name,value in [('Blocks processed',result.blocks),('Normal labels',result.labels.get('Normal',0)),('Failed labels',result.labels.get('Failed',0)),('New-event blocks',result.flagged)] %}<div class="metric">{{name}}<b>{{value}}</b></div>{% endfor %}</div><button type="button" onclick="window.print()">Print / Save PDF report</button><p>Ground-truth labels: {{result.labels}} · Events outside both vocabularies: {{result.unknown}}</p><p>New-event rule precision: {{'%.2f%%'|format(result.precision*100) if result.precision is not none else 'N/A'}} · Recall: {{'%.2f%%'|format(result.recall*100) if result.recall is not none else 'N/A'}}</p><p>F1-score: {{'%.2f%%'|format(result.f1*100) if result.f1 is not none else 'N/A'}}</p><small>Novelty is not proof of failure. Rule metrics use labelled blocks only.</small><h3>Uploaded data confusion matrix — new-event rule</h3>{% if result.labels.get('Normal',0)+result.labels.get('Failed',0) %}<table class="matrix"><tr><th>Actual / Rule</th><th>Not flagged</th><th>Flagged</th></tr><tr><th>Normal</th><td>{{result.tn}} (TN)</td><td>{{result.fp}} (FP)</td></tr><tr><th>Failed</th><td>{{result.fn}} (FN)</td><td>{{result.tp}} (TP)</td></tr></table>{% else %}<p>No labelled blocks available.</p>{% endif %}<h3>Model comparison on common supported windows</h3><table><tr><th>Model</th><th>Windows</th><th>Top-1</th><th>Top-5</th></tr>{% for s in result.stats %}<tr><td>{{['DeepLog','LogSENTRY'][loop.index0]}}</td><td>{{s[0]}}</td><td>{{'%.2f%%'|format(100*s[1]/s[0]) if s[0] else 'N/A'}}</td><td>{{'%.2f%%'|format(100*s[2]/s[0]) if s[0] else 'N/A'}}</td></tr>{% endfor %}</table><div class="grid">{% for j in [1,2] %}<div><h3>Top-{{1 if j==1 else 5}} accuracy</h3>{% for s in result.stats %}<p>{{['DeepLog','LogSENTRY'][loop.index0]}} {% if s[0] %}<progress max="100" value="{{100*s[j]/s[0]}}"></progress> {{'%.2f%%'|format(100*s[j]/s[0])}}{% else %}N/A{% endif %}</p>{% endfor %}</div>{% endfor %}</div><small>Observed next events are used for evaluation; windows containing new events are excluded from this fair comparison. These are not necessarily held-out data.</small><div class="grid">{% for title,items in [('Event frequency',result.counts),('New relative to baseline',result.novel)] %}<div><h3>{{title}}</h3>{% for e,n in items %}<div>{{e}} <progress value="{{n}}" max="{{items[0][1]}}"></progress> {{n}}</div>{% else %}None{% endfor %}</div>{% endfor %}</div></section>{% endif %}
<section><h2>Vocabulary expansion</h2><div class="cards"><div class="metric">Original DeepLog<b>17</b></div><div class="metric">Expanded LogSENTRY<b>29</b></div></div><p>12 additional event types in the saved model. No automatic retraining during upload.</p></section><section><h2>Saved offline experiments</h2><p>Historical Module 4 results, not calculated from the upload. Confidence analysis uses observed next events; not a live decision mechanism.</p><table><tr><th>Metric</th><th>DeepLog</th><th>LogSENTRY</th></tr>{% for k in ['top1_accuracy','top5_accuracy','test_loss'] %}<tr><td>{{{'top1_accuracy':'Top-1 accuracy','top5_accuracy':'Top-5 accuracy','test_loss':'Test loss'}[k]}}</td>{% for m in ['DeepLog','LogSENTRY'] %}<td>{{'%.2f%%'|format(100*reports.evaluation_results[m][k]) if k!='test_loss' else reports.evaluation_results[m][k]}}</td>{% endfor %}</tr>{% endfor %}</table>{% for name,data in reports.items() %}<details><summary>{{name.replace('_',' ')}}</summary><pre>{{data|tojson(indent=2)}}</pre></details>{% endfor %}</section><section><h2>Saved evaluation graphs</h2><div class="grid">{% for g in graphs %}<div><h3>{{g.replace('_',' ').replace('.png','')}}</h3><img src="{{url_for('graph',name=g)}}" alt="{{g}}"></div>{% endfor %}</div></section></main></body></html>'''
if __name__=='__main__': app.run(host='127.0.0.1',port=5000)

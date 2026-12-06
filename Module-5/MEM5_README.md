# Module 5 — LogSENTRY Dashboard and Model Integration

**Project:** LogSENTRY — Log-Based Anomaly Detection  
**Team:** 28  
**Member:** 5 — Navneet Singh

## 1. Objective

Develop a lightweight localhost dashboard that integrates the trained DeepLog and improved LogSENTRY models, evaluates uploaded HDFS event traces and visualizes experimental results from previous modules.

## 2. Implemented Features

- Flask-based localhost dashboard.
- Preprocessed HDFS event-trace CSV upload.
- Input validation and oversized-file handling.
- Integration of both trained PyTorch models.
- CPU-based model inference.
- Normal and failed ground-truth label distribution.
- Event frequency visualization.
- New-event detection.
- Top-1 and Top-5 next-event prediction accuracy.
- Dynamic confusion matrix for the new-event rule.
- Precision, recall and F1-score.
- Vocabulary expansion visualization.
- Historical concept-drift, confidence and EWC results.
- Historical evaluation graphs.
- Printable PDF analysis report.

## 3. Technologies Used

- Python
- Flask
- PyTorch
- HTML and CSS
- JSON and CSV

## 4. Installation and Execution

Open a terminal inside the Module-5 directory.

Create a Python virtual environment:

```powershell
py -3.11 -m venv .venv
```

Install Flask:

```powershell
.\.venv\Scripts\python.exe -m pip install flask
```

Install CPU-based PyTorch:

```powershell
.\.venv\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
```

Start the application:

```powershell
.\.venv\Scripts\python.exe app.py
```

Open the following address in a browser:

http://127.0.0.1:5000

## 5. Usage

1. Start the localhost dashboard.
2. Select a preprocessed event-trace CSV file.
3. Click Analyze.
4. Review the generated statistics and model comparison.
5. Examine the historical experimental results.
6. Use Print / Save PDF to export the report.

The supplied demo_event_traces.csv can be used for demonstration.

The prepare_dataset.py utility can extract the first 2,000 records from the original dataset.

## 6. Experimental Results

### Uploaded Dataset Evaluation

| Metric | 200-block sample | 2,000-block sample |
|---|---:|---:|
| Total blocks | 200 | 2,000 |
| Normal labels | 100 | 1,953 |
| Failed labels | 100 | 47 |
| New-event blocks | 10 | 1 |
| Prediction windows | 2,780 | 15,709 |
| DeepLog Top-1 accuracy | 92.37% | 97.62% |
| LogSENTRY Top-1 accuracy | 92.52% | 97.64% |
| New-event precision | 100% | 100% |
| New-event recall | 10% | 2.13% |
| New-event F1-score | 18.18% | 4.17% |

These results are calculated from uploaded demonstration samples and do not necessarily represent independent held-out test performance.

### Historical Model Evaluation

| Metric | DeepLog | LogSENTRY |
|---|---:|---:|
| Top-1 accuracy | 94.89% | 94.98% |
| Top-5 accuracy | 100% | 100% |
| Test loss | 0.10609 | 0.10510 |
| Vocabulary size | 17 | 29 |

Historical results are retrieved from the saved Module 4 experiments.

## 7. Dependencies on Previous Modules

The dashboard uses the preprocessing format, trained model checkpoints, vocabulary mappings, model configuration and experimental outputs produced by previous team members.

Module-5 must remain inside the same repository directory as Module 4.

## 8. Limitations

- Supports preprocessed event-trace CSV files rather than raw log files.
- Processes a maximum of 2,000 blocks per upload.
- Maximum request size is 100 MiB.
- New-event detection alone cannot identify every failure.
- Ground-truth labels are distinct from model predictions.
- Model comparison uses windows supported by both vocabularies.
- Real-time log streaming and automatic model retraining are not implemented.
- Historical confidence and EWC results are displayed rather than recomputed during uploads.

## 9. Conclusion

Module 5 integrates the trained models and previous experimental outputs into a functional localhost dashboard. It provides an accessible interface for model evaluation, event analysis, visualization and demonstration of the LogSENTRY framework.
# LogSENTRY – Improved Log-Based Anomaly Detection

## 1. Project Overview

LogSENTRY is an improved log-based anomaly detection system developed using the DeepLog research paper as the baseline.

The project focuses on identifying new log event types, studying concept drift, and preserving the prediction performance of the original model using Elastic Weight Consolidation (EWC).

## 2. Module 4 – Proposed System

**Module:** Improved LogSENTRY Implementation

The main objectives are:

- Dynamic vocabulary expansion.
- Detection and analysis of new log event templates.
- Incremental model fine-tuning using EWC.
- Confidence-based prediction analysis.
- Comparison between DeepLog and LogSENTRY.

## 3. Model Architecture

The implementation uses an LSTM-based next-event prediction model.

| Parameter | Value |
|---|---:|
| Embedding dimension | 64 |
| Hidden dimension | 64 |
| LSTM layers | 2 |
| Original event types | 17 |
| Expanded event types | 29 |
| New event types | 12 |
| Window size | 20 |

## 4. Concept Drift and New Event Analysis

The event vocabulary was expanded from 17 to 29 event types.

The dataset contained 5,366 occurrences of the 12 new event types.

The new-event presence rule achieved the following held-out test results:

- Accuracy: 97.7%
- Precision: 100%
- Recall: 21.5%
- F1-score: 35.39%

**Observation:** The rule achieved high precision but low recall. All 12 new event types appeared only in failed blocks in the analyzed dataset. This is a dataset-specific observation and does not establish causality.

## 5. Elastic Weight Consolidation (EWC)

EWC was used during fine-tuning to help preserve the original model's learned parameters.

Original event prediction performance:

| Stage | Top-1 Accuracy |
|---|---:|
| Before EWC | 95.00% |
| After EWC | 95.01% |

The results show that original event prediction performance remained nearly unchanged after fine-tuning.

## 6. DeepLog vs LogSENTRY

Evaluation on the same test windows using the original event vocabulary:

| Metric | DeepLog | LogSENTRY |
|---|---:|---:|
| Test Loss | 0.10609 | 0.10510 |
| Top-1 Accuracy | 94.89% | 94.98% |
| Top-5 Accuracy | 100% | 100% |

LogSENTRY showed a small improvement in Top-1 accuracy while maintaining Top-5 accuracy.

## 7. Confidence-Based Analysis

Four decision categories were studied:

1. Normal
2. Monitor
3. Likely Anomaly
4. New Template Candidate

The analysis uses a confidence threshold of 0.95 and actual next-event membership in the top-five predictions.

**Limitation:** This is an offline analysis. Actual next-event membership requires ground-truth information that is unavailable during live prediction. Therefore, this heuristic is not yet a deployable online decision mechanism.

## 8. Folder Structure

```text
Module 4/
│
├── Module_4_Improved_LogSENTRY.ipynb
├── README.md
│
├── models/
│   ├── logsentry_model.pth
│   ├── deeplog_baseline.pth
│   ├── event_vocabulary.json
│   └── model_config.json
│
├── Results/
│   ├── evaluation_results.json
│   ├── concept_drift_results.json
│   ├── ewc_results.json
│   └── confidence_analysis.json
│
└── graphs/
    ├── deeplog_vs_logsentry.png
    ├── new_event_frequency.png
    ├── confusion_matrix.png
    └── ewc_comparison.png
```

## 9. Technologies Used

- Python
- PyTorch
- LSTM
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Google Colab
- Elastic Weight Consolidation

## 10. Conclusion

The LogSENTRY implementation extends the original DeepLog vocabulary, investigates new event patterns, and applies EWC-based fine-tuning.

Experimental results show that the model maintains nearly the same original event prediction performance, with a small improvement in Top-1 accuracy.

The implementation also provides new-event analysis, confidence-based offline analysis, and visual evaluation results.

Further work includes improving new-event detection recall, developing a deployable confidence-based decision mechanism, and integrating the model with the project dashboard.

---

**Project:** LogSENTRY – Log-Based Anomaly Detection  
**Module:** Module 4 – Improved LogSENTRY Implementation  
**Team:** Team 28

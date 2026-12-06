# LogSENTRY – Log-Based Anomaly Detection

## 1. Project Overview

LogSENTRY is a log-based anomaly detection project developed as a capstone project. It is based on the research paper **DeepLog: Anomaly Detection and Diagnosis from System Logs through Deep Learning**.

The project aims to detect abnormal patterns in system logs and improve the baseline DeepLog approach by studying new log events, concept drift, and model performance.

## 2. Project Objectives

- Understand and reproduce the existing DeepLog approach.
- Parse raw system logs into structured log events.
- Train a baseline model for log anomaly detection.
- Analyse the limitations of the existing approach.
- Study the effect of new log events and concept drift.
- Develop an improved LogSENTRY system.
- Build a dashboard to visualize model predictions and evaluation results.

## 3. Project Modules

The project is divided into five modules.

### Module 1 – Log Ingestion, Parsing and Data Preparation

- Collect and prepare system log data.
- Parse raw logs using Drain3.
- Convert log messages into structured log events.
- Prepare the processed data for model training.

### Module 2 – DeepLog Baseline Implementation

- Reproduce the original DeepLog approach.
- Use an LSTM-based model for next-event prediction.
- Train and evaluate the baseline model.
- Save the trained model and evaluation outputs.

### Module 3 – Limitation Analysis and Concept Drift Simulation

- Study the limitations of the original DeepLog approach.
- Analyse changes in log-event patterns.
- Simulate concept drift and observe its effect on the baseline model.
- Document the observations and results.

### Module 4 – Improved LogSENTRY Implementation

- Expand the event vocabulary to support newly observed event types.
- Analyse new event patterns.
- Apply Elastic Weight Consolidation (EWC) as a continual-learning technique.
- Perform confidence-based analysis.
- Compare the baseline DeepLog model with the improved LogSENTRY model.
- Generate evaluation results and visualizations.

### Module 5 – LogSENTRY Dashboard

- Develop a Flask-based local dashboard.
- Integrate the trained DeepLog and LogSENTRY models.
- Support CSV upload and input validation.
- Display model predictions and performance comparisons.
- Visualize event frequencies and evaluation metrics.
- Generate analysis reports in PDF format.

## 4. System Workflow

1. Raw system logs are collected.
2. Drain3 parses the logs into structured events.
3. The processed event sequences are prepared for training.
4. The DeepLog baseline model is trained and evaluated.
5. Limitations and concept drift are analysed.
6. The improved LogSENTRY model is developed and evaluated.
7. The dashboard integrates the models and displays analysis results.

## 5. Technologies Used

-**Programming Language:** Python
- **Backend Framework:** Flask
- **Deep Learning Framework:** PyTorch
- **Frontend:** HTML and CSS
- **Data Handling:** Pandas and NumPy
- **Log Parsing:** Drain3
- **Machine Learning Model:** LSTM
- **Data Formats:** JSON and CSV

## 6. Repository Structure

```text
LogSentry-Capstone/
│
├── Module 3/
├── Module 4/
├── Module-5/
├── module1/
├── models/
├── results/
│
├── 02_DeepLog_Baseline.ipynb
├── MEM2_README.md
├── README.md
└── .gitignore
```

*Note: The repository also contains module-specific files and supporting resources inside these folders.*

## 7. Installation and Execution

Refer to the individual module folders for their installation requirements and execution instructions.

For the dashboard, follow the instructions provided in the Module-5 documentation.

## 8. Evaluation

The project evaluates the baseline and improved models using measures such as:

- Top-1 accuracy
- Top-5 accuracy
- Test loss
- Precision
- Recall
- F1-score
- Confusion matrix

The evaluation outputs and visualizations are available in the relevant module folders.

## 9. Limitations

- The current dashboard works with preprocessed event-trace CSV files.
- The dashboard supports a maximum of 2,000 blocks per upload.
- Raw-log processing, live streaming, and automatic model retraining are outside the current dashboard implementation scope.
- New-event detection performance depends on the patterns present in the analysed dataset.

## 10. Research Reference

Du, M., Li, F., Zheng, G., and Srikumar, V.  
**DeepLog: Anomaly Detection and Diagnosis from System Logs through Deep Learning.**  
ACM Conference on Computer and Communications Security (CCS), 2017.

## 11. Team Contributions

The project was developed collaboratively through five modules:

- Akshat Pandey – Log ingestion, parsing and data preparation.
- Shrishti Kashyap – DeepLog baseline implementation.
- Abhigyan Gaurav– Limitation analysis and concept drift simulation.
- Anuja Nag – Improved LogSENTRY implementation.
- Navneet Singh – Dashboard development and model integration.

---

**Project:** LogSENTRY – Log-Based Anomaly Detection  


# Student Performance Prediction Using Machine Learning

## Project Overview

This project uses machine learning classification algorithms to predict whether a student is likely to pass or fail based on demographic, family, and study-related information.

The goal is to explore student performance data, preprocess the data, train multiple classification models, and evaluate their predictive performance.

## Dataset

- **Source:** [UCI Machine Learning Repository – Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance)
- **Dataset:** Mathematics (`student-mat.csv`)
- **Records:** 395
- **Original attributes:** 33

The target variable is created using the final Mathematics grade (`G3`):

- Pass: G3 >= 10
- Fail: G3 < 10

The grade columns G1, G2, and G3 are excluded from the model inputs to avoid target leakage.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook

## Project Workflow

1. Dataset collection
2. Exploratory Data Analysis
3. Data cleaning
4. Feature engineering
5. Data preprocessing
6. Train-test split
7. Model training
8. Model evaluation
9. Cross-validation
10. Model selection
11. Model serialization

## Machine Learning Algorithms

- Logistic Regression
- Random Forest Classifier
- Gradient Boosting Classifier

## Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Confusion Matrix

## Project Structure

```text
Day 22/
├── data/
│   └── student-mat.csv
├── notebooks/
│   └── Student_Performance.ipynb
├── models/
│   └── best_model.pkl
├── src/
│   └── train.py
├── README.md
└── requirements.txt
```

## How to Run

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Download the dataset from UCI.
4. Place `student-mat.csv` inside the `data/` folder.
5. Open the notebook using Jupyter Notebook or VS Code.
6. Run the notebook cells sequentially.

## Limitations

- The dataset contains historical records from two Portuguese schools.
- The dataset is relatively small.
- Results may not generalize to other schools, countries, or student populations.
- Predictions should not be used to make high-stakes educational decisions.

## Future Improvements

- Build an interactive Streamlit application.
- Experiment with additional classification algorithms.
- Perform feature importance analysis.
- Evaluate model fairness and generalization on new data.

## Dataset Reference

Cortez, P. (2008). Student Performance. UCI Machine Learning Repository.

https://doi.org/10.24432/C5TG7T

## Author

Saloni Mhadlekar

Computer Science Engineering – Artificial Intelligence and Machine Learning
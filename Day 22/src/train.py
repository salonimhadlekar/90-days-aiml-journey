
import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)


# --------------------------------
# 1. Load Dataset
# --------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "student-mat.csv")

df = pd.read_csv(DATA_PATH, sep=";")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)


# --------------------------------
# 2. Data Cleaning
# --------------------------------

df = df.drop_duplicates().copy()

# Create target variable:
# 1 = Pass, 0 = Fail

df["result"] = (df["G3"] >= 10).astype(int)

# Remove grade columns to prevent data leakage

X = df.drop(columns=["G1", "G2", "G3", "result"])

y = df["result"]


# --------------------------------
# 3. Identify Feature Types
# --------------------------------

numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "category"]
).columns.tolist()


# --------------------------------
# 4. Preprocessing
# --------------------------------

numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)


# --------------------------------
# 5. Train-Test Split
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# --------------------------------
# 6. Define Models
# --------------------------------

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        random_state=42
    )
}


# --------------------------------
# 7. Train and Compare Models
# --------------------------------

trained_models = {}
results = []

for name, model in models.items():

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", model)
        ]
    )

    # Train model
    pipeline.fit(X_train, y_train)

    # Cross-validation on training data
    cv_scores = cross_val_score(
        pipeline,
        X_train,
        y_train,
        cv=5,
        scoring="f1"
    )

    # Test predictions
    y_pred = pipeline.predict(X_test)

    # Store model
    trained_models[name] = pipeline

    results.append({
        "Model": name,
        "CV F1": cv_scores.mean(),
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(y_test, y_pred, zero_division=0),
        "Recall": recall_score(y_test, y_pred, zero_division=0),
        "F1 Score": f1_score(y_test, y_pred, zero_division=0)
    })

    print(f"\n{name} trained successfully!")
    print("Cross-validation F1:", round(cv_scores.mean(), 3))


# --------------------------------
# 8. Compare Results
# --------------------------------

results_df = pd.DataFrame(results)

print("\nMODEL COMPARISON")
print(results_df.round(3).to_string(index=False))


# --------------------------------
# 9. Select Best Model
# --------------------------------

best_model_name = results_df.loc[
    results_df["CV F1"].idxmax(),
    "Model"
]

best_model = trained_models[best_model_name]

print("\nSelected model:", best_model_name)


# --------------------------------
# 10. Final Evaluation
# --------------------------------

y_pred = best_model.predict(X_test)

print("\nFINAL CLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Fail", "Pass"],
        zero_division=0
    )
)


# --------------------------------
# 11. Save Best Model
# --------------------------------

MODEL_DIR = os.path.join(BASE_DIR, "models")

os.makedirs(MODEL_DIR, exist_ok=True)

MODEL_PATH = os.path.join(MODEL_DIR, "best_model.pkl")

joblib.dump(best_model, MODEL_PATH)

print("\nBest model saved successfully!")
print("Saved location:", MODEL_PATH)


# --------------------------------
# 12. Test Saved Model
# --------------------------------

loaded_model = joblib.load(MODEL_PATH)

sample_student = X_test.iloc[[0]]

prediction = loaded_model.predict(sample_student)[0]

print("\nSAMPLE PREDICTION")

print(
    "Predicted result:",
    "Pass" if prediction == 1 else "Fail"
)

print("Actual result:", "Pass" if y_test.iloc[0] == 1 else "Fail")

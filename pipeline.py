import mlflow
import mlflow.sklearn
import joblib
from sklearn.model_selection import train_test_split
from data_ingestion import load_data
from train import build_classification_model, build_regression_model
from evaluation import evaluate_classification, evaluate_regression

def run_pipeline():
    df = load_data('B.csv')
    
    #1: Classification
    X_clf = df.drop(['placement_status', 'salary_package_lpa'], axis=1)
    y_clf = df['placement_status']
    X_train, X_test, y_train, y_test = train_test_split(X_clf, y_clf, test_size=0.2, random_state=42)
    
    mlflow.set_experiment("Placement_Classification")
    with mlflow.start_run():
        model = build_classification_model()
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        metrics = evaluate_classification(y_test, y_pred)
        
        for k, v in metrics.items(): mlflow.log_metric(k, v)
        mlflow.sklearn.log_model(model, "model")
        joblib.dump(model, 'model_classification.pkl')

    #2: Regression
    X_reg = df.drop(['placement_status', 'salary_package_lpa'], axis=1)
    y_reg = df['salary_package_lpa']
    X_train, X_test, y_train, y_test = train_test_split(X_reg, y_reg, test_size=0.2, random_state=42)

    mlflow.set_experiment("Salary_Regression")
    with mlflow.start_run():
        model = build_regression_model()
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        metrics = evaluate_regression(y_test, y_pred)
        
        for k, v in metrics.items(): mlflow.log_metric(k, v)
        mlflow.sklearn.log_model(model, "model")
        joblib.dump(model, 'model_regression.pkl')

if __name__ == "__main__":
    run_pipeline()
    print("berhasil dijalankan!")
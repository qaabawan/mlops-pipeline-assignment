import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from mlflow.tracking import MlflowClient

# MLflow local server se connect karne ke liye URL set karein
mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("Iris-Classification-Assignment")

print("Step 1: Data Ingest ho raha hai... [cite: 12]")
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)

print("Step 2: Model Train ho raha hai (Random Forest)... [cite: 9, 13]")
with mlflow.start_run() as run:
    # Model define aur train karein
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Model accuracy check aur log karein
    accuracy = model.score(X_test, y_test)
    mlflow.log_metric("accuracy", accuracy)
    print(f"Model Training Complete. Accuracy: {accuracy}")
    
    # Model ko MLflow Model Registry me register karein [cite: 14, 20]
    model_name = "IrisRandomForestModel"
    model_info = mlflow.sklearn.log_model(
        sk_model=model,
        artifact_path="model",
        registered_model_name=model_name
    )
    
    # PDF Requirement: Save model in registry aur assign alias 'Challenger' [cite: 20]
    print("Step 3: Model Registry me alias 'Challenger' assign ho raha hai... [cite: 20]")
    client = MlflowClient()
    
    # Latest version maloom karke us par 'Challenger' tag lagayein [cite: 20]
    latest_version = client.get_latest_versions(model_name)[0].version
    client.set_registered_model_alias(model_name, "Challenger", latest_version)
    
    print(f"Success! Iris Model Version {latest_version} register ho gaya aur alias 'Challenger' set ho chuka hai. [cite: 20]")

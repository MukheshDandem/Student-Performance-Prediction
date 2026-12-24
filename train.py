import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

data = pd.read_csv("student_data.csv")
X = data[["attendance","study_hours","sleep_hours","previous_marks","assignment_score","quiz_score"]]
y = data["performance"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

models = {
 "Logistic Regression": LogisticRegression(max_iter=1000),
 "Decision Tree": DecisionTreeClassifier(random_state=42),
 "Random Forest": RandomForestClassifier(random_state=42)
}
best_model, best_score = None, 0
for name, model in models.items():
    model.fit(X_train, y_train)
    score = accuracy_score(y_test, model.predict(X_test))
    print(name, "Accuracy:", score)
    if score > best_score:
        best_model, best_score = model, score

print("Best Accuracy:", best_score)
pickle.dump(best_model, open("model.pkl","wb"))
pickle.dump(scaler, open("scaler.pkl","wb"))
print("Model saved")

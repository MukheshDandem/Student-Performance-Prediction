# Student Performance Prediction - Project Report

## 1. Introduction
Many students struggle without early support. This project predicts student performance as Low, Moderate or High so teachers can help early.

## 2. Problem Statement
To predict student performance using attendance, study hours, sleep hours, previous marks, assignment score and quiz score.

## 3. Dataset
- 500 student records
- 6 input features and 1 target: performance
- No missing values

## 4. EDA Insights
- Higher attendance improves performance.
- More study hours lead to High performance.
- Previous marks strongly affect final performance.
- Low sleep hours reduce performance.

## 5. Models Used
- Logistic Regression - Accuracy: 0.97
- Decision Tree - Accuracy: 0.82
- Random Forest - Accuracy: 0.90
Best model is Logistic Regression.

## 6. Application
Streamlit app takes student details, predicts performance, shows Factor Analysis and Recommendations.

## 7. Ethical Considerations
No personal data is used. Prediction is only for student support, not punishment. Final decision is by the teacher.

## 8. Limitations
Dataset is small. Real factors like health and family issues are not included.

## 9. Future Scope
Add more data, attendance alerts, and teacher dashboard.

## 10. Conclusion
The model predicts student performance with 97% accuracy and helps in early intervention.

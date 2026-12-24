import pickle, pandas as pd
model=pickle.load(open("model.pkl","rb"))
scaler=pickle.load(open("scaler.pkl","rb"))
cols=["attendance","study_hours","sleep_hours","previous_marks","assignment_score","quiz_score"]
tests=pd.DataFrame([[100,10,8,100,100,100],[0,0,0,0,0,0],[50,2,5,40,50,40]],columns=cols)
print(model.predict(scaler.transform(tests)))
print("Testing DONE")

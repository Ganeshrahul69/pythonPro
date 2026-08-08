import pandas as pd 
from sklearn import tree
df = pd.read_csv("loan_approval.csv")
x = df[["Income","Credit_Score","Loan_Amount","Age","Employment_Years","Existing_Loans"]]
y= df["Approved"]
cls= tree.DecisionTreeClassifier()
cls.fit(x,y)
income = int(input("Enter your Monthly Income"))
cs= int(input("Enter your Credit Score"))
la= int(input("Enter your Loan Amount"))
age=int(input("AGE:"))
emp_yrs=int(input("Employee years"))
ex_lns=int(input("Existing Loans"))
approval_check =pd.DataFrame({
    "Income":[income],
    "Credit_Score":[cs],
    "Loan_Amount":[la],
    "Age":[age],
    "Employment_Years":[emp_yrs],
    "Existing_Loans":[ex_lns]
})
prediction = cls.predict(approval_check)
prob = cls.predict_proba(approval_check)
print(prediction)
print(prob)
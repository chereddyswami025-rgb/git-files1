import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

'''
Logistic Regression is a classification algorithm used to predict categories (classes).

👉Output is NOT a number
👉 Output is a class label
'''
data = {
    "Hours":[3, 7, 12, 1, 18, 9, 5, 14, 20, 6],
    "Marks":[30,35,40,45,50,55,60,32,38,58],
    "Result":[
    "Fail",
    "Fail",
    "Pass",
    "Fail",
    "Pass",
    "Fail",
    "Fail",
    "Pass",
    "Pass",
    "Fail"
]
    
}


df=pd.DataFrame(data)

x=df[['Hours','Marks']]
y=df['Result']
x_train,x_test,y_train,y_test=train_test_split(x,y,random_state=42,test_size=0.2)

print(x_train)
print(y_train)
print(x_test)
print(y_test)
model=LogisticRegression()
model.fit(x,y)
time,marks=map(float,input('enter value').split())
user_input=[[time,marks]]
prediction=model.predict(user_input)
print(prediction)
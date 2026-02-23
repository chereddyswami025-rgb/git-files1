import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


data = {
    "Area": [850, 900, 1200, 1500, 1800, 2000, 2200, 2400, 2600, 3000,
             3200, 3500, 4000, 1700, 2100, 2300, 2700, 2900, 3100, 3300],

    "Bedrooms": [2,2,3,3,3,4,4,4,5,5,
                 4,5,6,3,4,4,5,5,4,5],

    "Bathrooms": [1,1,2,2,2,3,3,3,4,4,
                  3,4,5,2,3,3,4,4,3,4],

    "Floors": [1,1,1,2,2,2,2,2,2,2,
               2,2,3,1,2,2,2,2,2,2],

    "Age": [20,18,15,10,8,5,4,6,3,2,
            1,2,1,12,7,5,3,4,2,1],

    "Parking": [1,1,1,2,2,2,2,3,3,3,
                2,3,3,1,2,2,3,3,2,3],

      
     "Price": [35,38,50,65,75,85,92,100,115,130,
              140,155,180,70,90,98,120,128,138,150]
}


df=pd.DataFrame(data)

x=df[["Area", "Bedrooms","Bathrooms","Floors","Age","Parking"]]
y=df["Price"]
x_train,x_test,y_train,y_test=train_test_split(x,y,random_state=42,test_size=0.2)
print('x_trainig:\n',x_train)
print('y_trainig:\n',y_train)
print('x_testing:\n',x_test)
print('y_testing:\n',y_test)
model=LinearRegression()
model.fit(x_train,y_train)

user_input=[[3150,3,2,1,18,3]]
predicted=model.predict(user_input)
print(predicted)
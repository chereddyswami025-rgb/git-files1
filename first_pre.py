#train_test_split used for splitting data into training and testing parts

'''
ichina data ni 2 parts kinda divide chesukuni 80% data ni training lo vadukuni migiliina 20% ni testing lo vadutundi
'''
'''

ee model data ni ila vadindi
[[1], [8], [3], [5], [4], [7]]#input while training
[2, 16, 6, 10, 8, 14]#output while trainig 
 #ante mundu pina unna data tho train iyindi

 #taravata kinda unna data ni testing lo use chesindi
[[2], [6]]#input while testing
[4, 12]#output while testing

'''

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

x=[[1],[2],[3],[4],[5],[6],[7],[8]]#x is input data,must be in 2d format
y=[2,4,6,8,10,12,14,16]#y is output data of x,it is in 1d format


#it returns all the below variables
x_train,x_test,y_train,y_test=train_test_split(
    x,y,test_size=0.2,random_state=42
)


#taking linearregression model
model=LinearRegression()


#training a model
model.fit(x_train,y_train)
print(x_train)#input data while training
print(y_train)#output data while training
print(x_test)#input data while testing
print(y_test)#output data while testing


#taking input from user
user_value=float(input('enter user input'))

#converting user input into 2d format
user_input=[[user_value]]

#making prediction on unseen data
prediction=model.predict(user_input)
print("predicted value::",prediction)


'''
Without random_state:
Every time you run the program →
Data splits differently.

With random_state=42:
Every time you run the program →
Data splits the same way.
'''

'''
test_size=0.2 i.e.
20% of data → Testing
80% of data → Training
'''
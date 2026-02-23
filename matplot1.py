'''Why do we need Matplotlib?
Matplotlib is a Python library used to create graphs and visualizations from data.

Numbers alone are hard to understand.
Graphs make it easy to:
understand trends 📈
compare values 📊
spot patterns and outliers 🔍
explain results to others'''





import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(start=5,stop=10,num=30)
#linspace is used to generate a fixed number of evenly spaced values between two given limits
#evenly means equal distance or equal gap b/w values
print(x)

# #define linear equation
m=2
c=3
y=m*x+c


'''Matplotlib is a Python library used to create graphs and visualizations from data.
A plot shows numbers as a picture so humans can understand data easily.'''
#x is used for input values,y is also input graph obtain by based on these points (x,y),here y depends on x
# plt.plot(x,y,label='y=2x+3')#it displays on graph
# plt.xlabel('x')#to label x axis with x
# plt.ylabel('y')#to label y axis with y 
# plt.xlim(0,10)#x axis
# plt.ylim(0,20)#y axis
# plt.grid(True)#it gives lines on a graph
# plt.savefig('linearequation.png')
# plt.legend()#to display label on plot
# plt.show()#to print plot



a=1
b=-4
c=4

x=np.linspace(start=-1,stop=7,num=400)

y=a*x**2-b*x+c

plt.plot(x,y,label='a*x**2-b*x+c')
plt.xlabel('x1')
plt.xlabel('y1')
# plt.xlim(0,10)
# plt.ylim(0,20)
plt.grid(True)
plt.show()

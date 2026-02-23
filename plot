'''What is plot() in Matplotlib?
plot() is a function in matplotlib.pyplot used to draw a line graph.'''


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Creating data
data = {
    "Book_Name": ["Python Basics", "Data Science", "Web Development", "AI Fundamentals", "Machine Learning"],
    "Pages": [120, 250, 180, 300, 400],
    "Price": [240, 500, 360, 600, 800]   # Assume price = 2 × pages
}

mydf1 = pd.DataFrame(data)
print(mydf1)
'''Create a line plot using 'Pages' column as X-axis values
and 'Price' column as Y-axis values from the dataframe 'df'''

plt.figure(figsize=(6,4))#width,length of the graph

#plt.plot(mydf1['Pages'],mydf1['Price'])
plt.plot(mydf1['Pages'],mydf1['Price'],linestyle='-.',color='red',marker='*')

#name given to the x-axis
plt.xlabel('no of pages')
#name given to the y-axis
plt.ylabel('price')
plt.title('pages and prices')


#customization

#add grid to the graph
plt.grid(True)

# plt.legend()#to display label on plot
plt.legend()

#to save the figure
plt.savefig('linearequation.png')


plt.show()
 

'''these are the additional linestyles and markers if you want use them'''



#linestyles
'''
"-" → Solid

"--" → Dashed

":" → Dotted

"-." → Dash-dot
'''



#markers
'''
🔹 Common Marker Types
Marker	Shape
"o"	Circle
"s"	Square
"^"	Triangle
"*"	Star
"x"	X mark
"+"	Plus
"."	Point
'''
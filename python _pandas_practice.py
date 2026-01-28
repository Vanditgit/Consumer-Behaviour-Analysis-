import pandas as pd
import numpy as np
#Q 1, 2
#s=pd.Series([100,200,300,400,500], index=['a','b','c','d','e'])
#print(s)
#Q3 4 
#source={'New York': 8000000,'Los Angeles':4000000,'chicago':2700000,'Houston':2300000,'Phoenix':1600000}
#s=pd.Series(source)
#print(s)
 
# Q4 
#random_integers=np.random.randint(1,100,9)
#s=pd.Series(random_integers)
#print(s)

''''data={'Name':['Alice','Bob','charlie','tom','jerry','spike'],
      'City':['New York','Los Angeles','chicago','Houston','phoenix','New joursey'],
      'Age':['25','30','35','40','30','32']}
df=pd.DataFrame(data,columns=['Name','Age','City'])'''
#print(df)
#df.to_csv('sample.csv',index=False)
#pd.read_csv('sample.csv')

'''s1 = pd.Series({'Name': 'John', 'Age': 28, 'City': 'Jabalpur'})
# df2 = pd.concat([df, s1.to_frame().T])
df.loc[6] = s1
print(df)

df2 = pd.DataFrame(columns=['Product', 'Price', 'Quantity','Discount'])

df2['Product'] = ['Laptop', 'Mouse', 'Keyboard']
df2['Price'] = [80000, 500, 1500]
df2['Quantity'] = [1, 2, 1] 
df2['Discount'] = [5, 10, 15]
print(df2)'''

'''s_concat=pd.concat([pd.Series([1,2,3]),pd.Series([4,5,6])],ignore_index=True)
print(s_concat)'''

'''df4 = pd.DataFrame({'Name':['A','B'],'Age':[20,21]})
df5 = pd.DataFrame({'Name':['C','D'],'Age':[22,23]})
df1=pd.concat([df4,df5],ignore_index=True,axis=1)
print(df1)
'''
''''source=pd.Series([1,2,3,4,5])
df1=pd.concat([df,source.to_frame()])
df2=pd.DataFrame({'Name':['tom','Jerry','har','Nanak','jaha'],'Age':[22,23,24,25,26]})
print(df2)'''

'''data=[1,20,30,90,5]
my_series=pd.Series(data)
series_max=my_series.max()
series_sum=my_series.sum()
series_min=my_series.min()

print(my_series)
print("Max:",series_max,"Min:",series_min,"Sum:",series_sum)'''

#doubt in question - the values of data frame are droping only for name , age , work experience 
'''df1=pd.DataFrame({'Name':['A',pd.NA,'C','D'],'Age':[20,pd.NA,22,23],'gender':['M',pd.NA,pd.NA,'F'],'city':['NY',pd.NA,pd.NA,'HO'],'work_experience':[2,pd.NA,4,5]})
df1_cleaned=df1.dropna()
print(df1_cleaned)'''


'''df1=pd.DataFrame({'Name':['A','pd.NA','C','D'],'Age':[20,pd.NA,22,23],'gender':['M','F','pd.NA ','F'],'city':['NY','LA','pd.NA ','HO'],'work_experience':[2,pd.NA,4,5]})
df1['gender'] = df1['gender'].fillna(df1['gender'].mean())
print(df1)'''

'''def add(x):
      return x+5 
df1=pd.DataFrame({'Maths':[90,80,70,60],'Science':[85,75,65,55]})
df1['Maths']=df1['Maths'].apply(add)
print(df1)
'''


'''df1=pd.DataFrame(
    {
        'Title':['hello people','MP3','Jevan','into the wild','life of pie','game of throns'],
        'Rating':[5,7,9,7,8,6],
        'Genre':['Drama','Love','Action','Drama','Action','Action']})
filtered_df=df1[(df1['Genre'] == 'Action') & (df1['Rating'] > 7)]
print(filtered_df)
'''


'''df1=pd.DataFrame({
    'OrderID':[1,2,3,4,5,6,7,8,9,10],
    'Item':['Aloo','Pyaaz','Bhindi','PS4','Chocolate','Cold Drink','Chips','Water Bottle','Jal Jeera','Bulb'],
    'Quantity':[44,66,33,2,5,5,7,22,56,2]
    })
filtered_df=df1[(df1['Quantity']>10)]
print(filtered_df)'''

'''import matplotlib.pyplot as plt
Categories=['A','B','C','D','E']
Values=[10,20,15,25,50]
size=['XS','S','M','L','XL']
color='green','blue','black','yellow'
edgecolor='red'
y_error=[1,2,3,4,5]
length = len(Values)
plt.bar(Categories,Values,width=1.1,color=('black','red','blue','yellow'),edgecolor='red',yerr=y_error)
plt.xlabel(Categories,color='green')
plt.ylabel(Values,color='yellow')
plt.grid(axis ='y',
         linewidth=1)
plt.xticks(Categories,size)
plt.legend()
plt.title('Verticle Bar Graph Example')
plt.show()'''

'''import matplotlib.pyplot as plt
x_values=[1,4,3,2,5,6]
y_values=[2,3,5,8,9,11]
x1_values=[2,4,6,8,6,4]
y1_values=[1,2,3,4,5,6]
plt.plot(x_values,y_values,x1_values,y1_values,linestyle='-',color='red',marker='o',label='red')
plt.plot(x1_values,y1_values,linestyle=':',color='yellow',marker='o',label='yellow')
plt.xlim(0,11)
plt.ylim(0,11)
plt.xlabel('Time (Days)')
plt.ylabel('Stock price (USD)')
plt.title('stock prices over time')
plt.legend()
plt.show()'''



'''import matplotlib.pyplot as plt
 
student_height=[122,135,142,121,193,155,144,188,153,109]
student_weight=[110,132,194,176,145,104,145,135,145,152]

Range_In=[0,25,50,75,100,125,150,175,200,225]
sizes=[50,100,150,200,250]
colors=[10,20,30,40,50]
plt.xlabel('student emotional inteigence')
plt.ylabel('student intelligence')
plt.title('student level')
plt.scatter(student_height,Range_In,color='red',marker='^',s=10) 
plt.scatter(student_weight,Range_In,color='blue',marker='<',s=11)
plt.show()'''


import matplotlib.pyplot as plt
import numpy as np
'''values=[115,130,145,310]
label_val=['red','blue','green','yellow']
plt.pie(values,labels=label_val,radius=1.5,startangle=45,autopct='%0.01f%%',explode=[0,0.2,0,0],shadow=True)
plt.axis('equal')
plt.show()'''


'''data=[10,20,30,42,55,94,72,63,85,32]
plt.hist(data,color='green',bins=8)
plt.grid(True)
plt.show()'''

'''data=[25,30,35,40,45,50,55,60,65,70,75,80]
plt.boxplot(data,notch=True,whis=2.5)
plt.title('happy Index')
plt.ylabel('personal happyness')
plt.xlabel('personal emotion ')
plt.show()'''


'''x=[20,30,40,50,60,45]
y=[10,34,86,34,23,56]
w=[32,55,21,64,1,23]
z=[34,65,76,23,56,23]
plt.fill_between(x,y,alpha=0.4,color='skyblue')
plt.fill_between(w,z,alpha=0.5,color='hotpink')
plt.show()'''

'''x,y=np.meshgrid(np.linspace(-1,stop=1,num=100),np.linspace(-1,stop=1,num=100))
z=np.sin(x)**2 + np.cos(10+y*y)* np.cos(x)
plt.contour(x,y,z,200,cmap='viridis')
plt.show()'''
'''fig=plt.figure(figsize=(14,6))
ax=fig.add_subplot(111,projection='3d')
ax.plot_surface(x,y,z,cmap='viridis')
ax.set_title('3D-Plot')
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
plt.show()'''


'''r=np.arange(0,2,0.01)
theta=2*np.pi*r
ax=plt.subplot(111,projection='polar')
ax.plot(theta,r)
ax.set_rmax(2)
ax.set_rticks([1,1.5,2])
ax.set_rlabel_position(0)
plt.show()'''

'''x=np.random.randn(1000)
y=np.random.randn(1000)
plt.hexbin(x,y,gridsize=25,cmap='Blues')
plt.colorbar()
plt.show()'''

'''x=[0,0,0]
y=[0,0,0]
u=[250,-50,-25]
v=[600,120,300]
plt.quiver(x,y,u,v)
plt.title('Quiver Plot')
plt.show()'''


'''x=np.linspace(-300,300,10)
y=np.linspace(-300,300,10)
x,y=np.meshgrid(x,y)
u=-y 
v=x
plt.streamplot(x,y,u,v,color='Blue',density=1.5,linewidth=0.5 ,arrowsize=1)
plt.title('stream plot')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.grid(True)
plt.show()'''
from mpl_toolkits import mplot3d
'''x=np.linspace(1,15,100)
y=np.sin(x)
z=np.cos(x)
fig=plt.figure()
ax=plt.axes(projection='3d')
ax.plot3D(x,y,z,color='Grey')
plt.show()'''

'''fig=plt.figure()
ax=fig.add_subplot(111,projection='3d')
x=np.random.standard_normal(100)
y=np.random.standard_normal(100)
z=np.random.standard_normal(100)
a=np.random.standard_normal(100)
b=np.random.standard_normal(100)
c=np.random.standard_normal(100)
ax.scatter(x,y,z,color='green',s=50)
ax.scatter(a,b,c,color='blue',s=5)
plt.title('3d scatter plot')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.show()
'''

'''fig=plt.figure()
ax=fig.add_subplot(111,projection='3d')
categories=['A','B','C','D']
x_pos=range(len(categories))
values=[10,20,40,53]
ax.bar(x_pos,values,zs=,zdir='y',alpha=0.8)
plt.show()'''



'''fig=plt.figure()
ax=fig.add_subplot(111,projection='3d')
x,y=np.meshgrid(np.arange(-50,5,0.25),np.arange(-50,50,0.25))
z=np.sin(np.sqrt(x**2,y**2))
ax.plot_surface(x,y,z,cmap='viridis')
plt.title('3D surface plot')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.show()'''

x=np.linspace(0,10,50)
y=np.sin(x)
x_bar=['A','B','C','D']
y_bar=[10,30,40,20]
data_hist=np.random.randn(100)
fig,axs=plt.subplot(2,2,figsize=(10,10))


axs[0,0].plot(x,y)
axs[0,0].set_title('line Plot')

axs[0,1].scatter(x,y)
axs[0,1].set_title('Scatter Plot')

axs[1,0].bar(x,y)
axs[1,0].set_title('bar graph')

axs[1,1].hist(x,y)
axs[1,1].set_title('hist graph')

plt.show()
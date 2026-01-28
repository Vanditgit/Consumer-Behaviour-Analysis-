import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
'''
df = pd.read_csv('./data/data.csv')

cols = df.columns.tolist()

for col in cols:
    print(col, df[col].unique())

df["Discount Applied"] = df["Discount Applied"].replace({"Yes": 1, "No": 0})

df["Gender"]=df["Gender"].replace({'Male':1, 'Female':0})
df["Size"]=df["Size"].replace({'S':0,'M':1,'L':2,'XL':3})
df["Subscription Status"] = df["Subscription Status"].replace({"Yes":1,"No":0})
df["Frequency of Purchases"] = df["Frequency of Purchases"].replace({"Bi-Weekly":0,"Weekly":0,"Fortnightly":1,"Monthly":1,"Quarterly":2,"Annually":3})
df["Promo Code Used"] = df["Promo Code Used"].replace({"Yes":1,"No":0})
df["Payment Method"] = df["Payment Method"].replace({"Cash":0,"Venmo":0,"Debit Card":0,"Bank Transfer":1 ,"PayPal":1,"Credit Card":2})
df["Shipping Type"]=df['Shipping Type'].replace({"Next Day Air":0,"Express":1,"2-Day shipping":1,"Standard":2,"Store Pickup":2})

df['is_red']    = df['Color'].isin(['Red', 'Maroon', 'Pink', 'Magenta', 'Brown', 'Orange'])
df['is_blue']   = df['Color'].isin(['Blue', 'Torquoise', 'Purple', 'Violet', 'Teal', 'Lavendar'])
df['is_black']  = df['Color'].isin(['Black', 'Charcoal', 'Silver'])
df['is_white']  = df['Color'].isin(['White'])
df['is_green']  = df['Color'].isin(['Green', 'Olive'])
df['is_yellow'] = df['Color'].isin(['Yellow', 'Gold', 'Peach', 'Beige'])

df["is_Clothing"] = df['Category'] == 'Clothing'
df["is_Footwear"] = df['Category'] == 'Footware'
df["is_Outerwear"] = df['Category'] == 'Outerwear'
df["is_Accessories"] = df['Category'] == 'Accessories'

df["is_Clothing"].replace({True:1,False:0},inplace=True)
df["is_Footwear"].replace({True:1,False:0},inplace=True)
df["is_Outerwear"].replace({True:1,False:0},inplace=True)
df["is_Accessories"].replace({True:1,False:0},inplace=True)

df["is_Winter"] = df['Season'] == 'Winter'
df["is_Spring"] = df['Season'] == 'Spring'
df["is_Summer"] = df['Season'] == 'Summer'
df["is_Fall"] = df['Season'] == 'Fall'

df["is_Winter"].replace({True:1,False:0},inplace=True)
df["is_Spring"].replace({True:1,False:0},inplace=True)
df["is_Summer"].replace({True:1,False:0},inplace=True)
df["is_Fall"].replace({True:1,False:0},inplace=True)


df['is_red'].replace({True: 1, False: 0}, inplace=True)
df['is_blue'].replace({True: 1, False: 0}, inplace=True)
df['is_black'].replace({True: 1, False: 0}, inplace=True)
df['is_white'].replace({True: 1, False: 0}, inplace=True)
df['is_green'].replace({True: 1, False: 0}, inplace=True)
df['is_yellow'].replace({True: 1, False: 0}, inplace=True)

df.drop(columns=['Color'], inplace=True)
df.drop(columns=['Season'], inplace=True)
df.drop(columns=['Category'], inplace=True)

df.to_csv('processed_data.csv', index=False)
'''

df = pd.read_csv('./processed_data.csv')
corr = df.corr(numeric_only=True)

sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.1f',annot_kws={'size':5})
plt.show()

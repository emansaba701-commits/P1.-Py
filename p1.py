import pandas as pd
import numpy as np
                # Series in pandas
labels=('a','b','c')
my_list=[1,2,3]
arr=np.array([12,45,86])
d={1:56,2:86,3:655}
print(pd.Series(my_list))
#for custom indexing(sab mai kr skty ha either arr,list_sab dict mai nahi (key:value))
print(pd.Series(my_list,index=labels))
print(pd.Series(arr))
print(pd.Series(d))
print("="*49)
                # Datafarme in pandas
data={"Name":["saba","sana","linda"],
                       "Age":[19,17,30],
                       "salary":[56744,57875,7575]}
dt=pd.DataFrame(data)                       
print(dt)
#hum list ki help se b dataframe bana sakty ha per aus mai header by default hota ha       
data2=[["saba", 19 ,86478],
             ["linda",18,5787],
             ["sana",23,86556]]
df=pd.DataFrame(data2)     
print(df) 
print("="*49)  
# list mai agr header dalna ho tu 
column=["Name","age","salary"]  
df=pd.DataFrame(data2,columns=column)     
print(df)   
print("="*49)                   
         # selection and indexing of colunm
print(dt)         
z=df["Name"]    
print(z)   
print(df[["Name","age"]])
print("="*49)
            # creating a colunm
data["designation"]=["Eng.","IT specilatis","AI/ML engineer"]  
print(pd.DataFrame(data))  
print("="*49)  
                  # remove a colunm
print(dt)                  
z=dt.drop('Age',axis=1)   
#agr actual mai remove karna hotu inplace ture lagta ha 
#z=dt.drop("Age",axis=1,inplace = True)   
print(z)
v=dt.drop(["Age","salary"],axis=1)
print(v)
                 # remove a row
print(dt)                 
z=dt.drop(0,axis=0)  
print(z)  
print("="*49)  
               # selection and indexing a row
print(dt)
a=dt.loc[0]  #location
print(a)  
a=dt.loc[[0,1]]
print(a)  
x=dt.iloc[2]  
print(x)
print("="*49)
   #selection of subset of rows and colunms
print(dt)   
e= dt.loc[[0,1]] [["Age","salary"]] 
print(e)                  
e=dt.loc[[1,2]] [["Name","Age"]]
print(e)
print("="*49)
        # conditional
print("\n",dt)
print(dt[dt["Age"]>=18])
p=dt[(dt["Age"]>=18) & (dt["Name"]=="saba")]
print(p)
        
        
import pandas as pd
number=[5,10,15,20]
df=pd.Series(number)
print("printing the series:\n",df)


#customization index
df=pd.Series(number,index=['w','x','y','z'])
print("customization index seires:\n",df)

#creating a dataframe with the following data:
data={"name":["Ravi","Kiran","Meena"],
      "age":[22,25,28],
      "city":["chennai","Bangalore","Hyderabad"]}
df=pd.DataFrame(data)
print(df)

#printing only the name column
name_col=df["name"]
print("printing the name column:\n",name_col)

#printing name and city column together
name_city=df[["name","city"]]
print("printing the name and city column:\n",name_city)

#row operations
label_based=df.loc[1]
print("printing row using loc:",label_based)

position_based=df.iloc[1]
print("printing row using iloc:",position_based)

#printing first two rows of the dataframe using slicing
slice=df[0:2]
print("using slicing",slice)

#filtering
filt=df[df["age"]>23]
print("using filtering",filt)

#adding a new column
df["salary"]=[30000,40000,50000]
print("data after adding salary",df)

#Modifying a column
df["age"]=df["age"]+1
print("modifying a column",df)


#conditional update
df.loc[df["name"]=="Kiran","age"]+=1
print("using conditional statement:",df)
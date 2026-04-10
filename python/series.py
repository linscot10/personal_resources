import pandas as pd
df=pd.DataFrame({
"YES":[100,30],"NO":[200,50]
})

feedback=pd.DataFrame({"Bob":['I liked it',"It was awful"],"Sue":["Pretty good","Bland"]}, index=["Product A","Product B"])
# print(df)
# print(feedback)

print(pd.Series([1,2,3,4,5]))

producct=pd.Series([30,40,50], index=["A","B","C"], name="Product")
print(producct)

reviews=pd.read_csv("Path/link")

reviews.shape
reviews.head()
import pandas as pd
data={
    "Student":["Aisha", "Rahul", "Neha", "Arun"],
    "Marks":[85, 72, 91, 68]
}
df=pd.DataFrame(data)
print(df)
print("Average Marks:",df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
top_student=df.loc[df["Marks"].idxmax()]
print("Top Scorer:", top_student["Student"])
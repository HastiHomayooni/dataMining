import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("processed_data.csv")


# نمودار جعبه‌ای
plt.figure(figsize=(8,5))
sns.boxplot(x="Gender", y="Age", data=df)
plt.title("Age distribution of customers by gender")
plt.show()

# نمودار میله‌ای
sns.countplot(x="Gender", data=df)
plt.title("Number of customers by gender")
plt.show()

# نمودار میله‌ای
plt.figure(figsize=(8,5))
sns.countplot(y="Payment_Method", data=df, order=df["Payment_Method"].value_counts().index)
plt.title("Most commonly used payment methods")
plt.xlabel("Number of transactions")
plt.show()

# نمودار دایره‌ای
payment_counts = df["Payment_Method"].value_counts()
payment_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title("Payment methods share")
plt.ylabel("")
plt.show()

monthly_sales = df.groupby("YearMonth")["FinalPrice"].sum()
# نمودار خطی
monthly_sales.plot(kind='line', marker='o', figsize=(10,5))
plt.title("Monthly sales trend (after discount)")
plt.xlabel("mounth")
plt.ylabel("sales")
plt.grid(True)
plt.show()


weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
weekday_sales = df.groupby("Weekday")["FinalPrice"].sum().reindex(weekday_order)

plt.figure(figsize=(10,4))
sns.barplot(x=weekday_sales.index, y=weekday_sales.values)
plt.title("Sales by day of the week")
plt.ylabel("final sales")
plt.xticks(rotation=45)
plt.show()

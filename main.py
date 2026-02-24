
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dataset.csv")  

# print(df.head())         # نمایش ۵ سطر اول
# print(df.info())         # اطلاعات کلی
# print(df.describe())     # خلاصه آماری داده‌های عددی

#گمشده ها
print(df.isnull().sum())  
# حذف سطرهایی که سن یا جنسیت ندارند
df = df.dropna(subset=["Age", "Gender"])


df['Purchase_Date'] = pd.to_datetime(df['Purchase_Date'])  # تبدیل به datetime
df['Month'] = df['Purchase_Date'].dt.month
df['Weekday'] = df['Purchase_Date'].dt.day_name()
df['YearMonth'] = df['Purchase_Date'].dt.to_period('M')


discount_rate = 0.10
# 'DiscountAmount'
df["DiscountAmount"] = df.apply(
    lambda row: row["Total_Amount"] * discount_rate if row["Discount_Applied"] == "Yes" else 0,
    axis=1
)
#'FinalPrice'
df["FinalPrice"] = df["Total_Amount"] - df["DiscountAmount"]


df.to_csv("processed_data.csv", index=False)

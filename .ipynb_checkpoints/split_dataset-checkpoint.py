import pandas as pd
from sklearn.model_selection import train_test_split

# โหลดข้อมูลจากไฟล์ CSV
df = pd.read_csv("dataset7_cleaned.csv")

# แบ่งข้อมูล 90% เทรน และ 10% เทส
train_df, test_df = train_test_split(df, test_size=0.1, random_state=42)

# บันทึกเป็นไฟล์ใหม่
train_df.to_csv("train_dataset.csv", index=False)
test_df.to_csv("test_dataset.csv", index=False)

print("ไฟล์ train_dataset.csv และ test_dataset.csv ถูกสร้างเรียบร้อยแล้ว")

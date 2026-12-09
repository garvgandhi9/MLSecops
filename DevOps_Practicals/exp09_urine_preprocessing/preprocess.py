# Urine Test Dataset Preparation for Health-Status Classification
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

df = pd.read_csv("urine_test_data.csv")
print("Shape:", df.shape)
print(df.head())

# 1. Identify missing values
print("\nMissing values:")
print(df.isnull().sum())

# 2. Handle missing values
num_cols = df.select_dtypes(include="number").columns
cat_cols = df.select_dtypes(include="object").columns

df[num_cols] = df[num_cols].fillna(df[num_cols].median())
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

print("\nMissing values after handling:", df.isnull().sum().sum())

# 3. Encode categorical attributes
df = df.drop(columns=["patient_id"])   # id is not useful for prediction
cat_cols = df.select_dtypes(include="object").columns
print("\nCategorical columns:", list(cat_cols))

encoders = {}
for col in cat_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le
    print(f"{col}: {dict(zip(le.classes_, le.transform(le.classes_)))}")

print("\nEncoded data:")
print(df.head())

# 4. Prepare features (X) and target (y) for classification
X = df.drop(columns=["health_status"])
y = df["health_status"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("\nX_train:", X_train.shape, " X_test:", X_test.shape)
print("Class counts:")
print(y.value_counts())

df.to_csv("urine_ready.csv", index=False)
print("\nDataset ready for classification -> urine_ready.csv")


import pandas as pd
from pathlib import Path

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "AI_IDS_IPS_Synthetic_Network_Traffic.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("Dataset Loaded Successfully!")

# Remove unnecessary columns
df = df.drop(columns=[
    "timestamp",
    "source_ip",
    "destination_ip"
])

# Encode protocol
df = pd.get_dummies(
    df,
    columns=["protocol"],
    dtype=int
)

# Encode target labels
label_encoder = LabelEncoder()

df["label"] = label_encoder.fit_transform(df["label"])

# Separate features and target
X = df.drop(columns=["label"])
y = df["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

print("\n===== PREPROCESSING RESULTS =====")

print("\nFeature Columns:")
print(X.columns.tolist())

print("\nTraining Data Shape:")
print(X_train.shape)

print("\nTesting Data Shape:")
print(X_test.shape)

print("\nTraining Labels:")
print(y_train.value_counts())

print("\nTesting Labels:")
print(y_test.value_counts())

print("\nLabel Mapping:")
for index, label in enumerate(label_encoder.classes_):
    print(f"{label} = {index}")

print("\nPreprocessing Completed Successfully!")

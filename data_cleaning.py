import pandas as pd
df = pd.read_csv("customer_sales.csv")
print("Dataset Shape")
print(df.shape)
print("\nColumns")
print(df.columns)
print("\nInfo")
print(df.info())
print("\nMissing Values")
print(df.isnull().sum())
print("\nDuplicates")
print(df.duplicated().sum())
print(df["City"].unique())
df["Email"] = df["Email"].fillna("Unknown")
df["SalesAmount"] = df["SalesAmount"].fillna(
    df["SalesAmount"].median()
)
df = df.drop_duplicates()
df["City"] = df["City"].str.strip()
df["City"] = df["City"].str.title()
df["City"] = df["City"].replace(
    "Vizag",
    "Visakhapatnam"
)
df["DateOfBirth"] = pd.to_datetime(
    df["DateOfBirth"],
    errors="coerce"
)
df["JoinDate"] = pd.to_datetime(
    df["JoinDate"]
)
today = pd.Timestamp.today()

df["CustomerAge"] = (
    (today - df["DateOfBirth"]).dt.days // 365
)
df["JoinYear"] = df["JoinDate"].dt.year
df["JoinMonth"] = df["JoinDate"].dt.month_name()
df = df[df["SalesAmount"] >= 0]
df.to_csv(
    "analysis_ready_dataset.csv",
    index=False
)
print("Dataset cleaned successfully")
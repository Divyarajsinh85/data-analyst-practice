#first code for pandas 

from pathlib import Path 
import pandas as pd 

RAW = Path(__file__).resolve().parent.parent /"data"/"raw" 

df = pd.read_csv(RAW / "online_retail_cleaned.csv", parse_dates=["invoicedate"])


print(df.head(5))
print(df.tail(5))
print(df.columns)

print(df["total_price"].describe()["std"])
print(df["total_price"].describe()["mean"])

print(df.iloc[2][["stockcode", "quantity"]])
print(df[["stockcode", "quantity"]].head(3))

print(df["quantity"].isnull().sum())

print(df[["invoice", "stockcode", "description", "quantity", "invoicedate","price", "customer_id", "country", "is_cancelled", "total_price"]].isnull().sum())

print(df.isnull().sum())

df["customer_id"] = df["customer_id"].fillna("8599")
print(df["customer_id"].isnull().sum())   # should print 0

df = df.rename(columns={"customer_id": "customer_ie"})
print(df.columns.tolist())

df["reviwe"] = [0 for i in range (len(df))]
print(df.columns.to_list())

df.to_csv("data/processed/clean1.csv"  , index = False)

#Which 5 countries have the highest total sales?

print(df["country"].unique())

valid = df[df["is_cancelled"]== False]
top5 = valid.groupby("country")["quantity"].sum().nlargest(5)
print(top5)

op = df[df["is_cancelled"] == True]
last5 = op.groupby("country")["total_price"].sum().nlargest(5)
print(last5)

cancelled = df[df["is_cancelled"] == True]
loss = cancelled["total_price"].sum()
print(loss)

gross = df[df["is_cancelled"] == False]["total_price"].sum()
print(round(abs(loss) / gross * 100, 2), "%")


#dates 
df["invoicedate"] = pd.to_datetime(df["invoicedate"])
print(df["invoicedate"].head())

sales = df[df["is_cancelled"] == False]
weekly = sales.groupby(sales["invoicedate"].dt.to_period("W"))["total_price"].sum()
print(weekly.nlargest(10))

# best months for UK

uk = sales[sales["country"] == "United Kingdom"]
top3 = uk.groupby(uk["invoicedate"].dt.to_period("M"))["total_price"].sum().nlargest(3)
print(top3)
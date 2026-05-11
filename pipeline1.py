import csv
import pandas as pd

print("Leyendo datasets...")
web = pd.read_csv(
    "data/Web_Orders.txt",
    sep=";",
    skiprows=1,
    header=None,
    names=[
        "ID",
        "INV",
        "PCODE",
        "DATE",
        "CATALOG",
        "QTY",
        "CUSTOMER",
    ],
    engine="python",
    quoting=csv.QUOTE_NONE
)

web = web.apply(
    lambda col: col.str.strip('"') if col.dtype == "object" else col
)

catalog = pd.read_csv(
    "data/Catalog_Orders.txt",
    sep=",",
    header=0,
    engine="python",
    quoting=csv.QUOTE_NONE
)

catalog = catalog.apply(
    lambda col: col.str.strip('"') if col.dtype == "object" else col
)

catalog.columns = [
    "ID",
    "INV",
    "DATE",
    "CATALOG",
    "PCODE",
    "QTY",
    "CUSTOMER"
]

catalog = catalog[
    ["ID","INV","PCODE","DATE","CATALOG","QTY","CUSTOMER"]
]

products = pd.read_csv(
    "data/products.txt",
    sep=",",
    header=0,
    engine="python",
    quotechar='"'
)
print("Datasets cargados correctamente")

print("Transformando datos...")
orders = pd.concat([web, catalog], ignore_index=True)
orders["CATALOG"] = orders["CATALOG"].astype(str).str.strip()

def clean_catalog(x):
    x = str(x).lower().strip()
    replacements = {
        "pet": "Pets",
        "pets": "Pets",
        "pest": "Pets",
        "toy": "Toys",
        "toys": "Toys",
        "tosy": "Toys",
        "sport": "Sports",
        "sports": "Sports",
        "sporst": "Sports",
        "gardning": "Gardening",
        "gardening": "Gardening",
        "gardenings": "Gardening",
        "software": "Software",
        "softwars": "Software",
        "collectible": "Collectibles",
        "colectibles": "Collectibles",
        "collectibles": "Collectibles"
    }

    return replacements.get(x, x)

orders["CATALOG"] = orders["CATALOG"].apply(clean_catalog)

orders["PCODE"] = (
    orders["PCODE"]
    .astype(str)
    .str.replace("O", "0")
    .str.strip()
)

products["PCODE"] = (
    products["PCODE"]
    .astype(str)
    .str.replace("O", "0")
    .str.strip()
)

orders["DATE"] = pd.to_datetime(
    orders["DATE"],
    errors="coerce",
    dayfirst=True
)

orders = orders.dropna()

orders["QTY"] = pd.to_numeric(
    orders["QTY"],
    errors="coerce"
)

products["PRICE"] = pd.to_numeric(
    products["PRICE"],
    errors="coerce"
)

products["COST"] = pd.to_numeric(
    products["COST"],
    errors="coerce"
)
orders = orders.dropna()

final_df = orders.merge(
    products,
    on="PCODE",
    how="left"
)

final_df["TOTAL_SALES"] = (
    final_df["QTY"] * final_df["PRICE"]
)
print("Transformación completada")
print("Creando dimensiones...")

dim_product = final_df[
    ["PCODE", "DESCRIP", "TYPE", "supplier", "PRICE", "COST"]
].drop_duplicates()

dim_product.columns = [
    "pcode",
    "description",
    "type",
    "supplier",
    "price",
    "cost"
]

dim_product.insert(
    0,
    "product_id",
    range(1, len(dim_product)+1)
)

dim_customer = final_df[
    ["CUSTOMER"]
].drop_duplicates()

dim_customer.columns = [
    "customer_name"
]

dim_customer.insert(
    0,
    "customer_id",
    range(1, len(dim_customer)+1)
)

dim_category = final_df[
    ["CATALOG"]
].drop_duplicates()

dim_category.columns = [
    "category_name"
]

dim_category.insert(
    0,
    "category_id",
    range(1, len(dim_category)+1)
)

dim_time = final_df[
    ["DATE"]
].drop_duplicates()

dim_time.columns = [
    "full_date"
]

dim_time["day"] = dim_time["full_date"].dt.day
dim_time["month"] = dim_time["full_date"].dt.month
dim_time["year"] = dim_time["full_date"].dt.year

dim_time.insert(
    0,
    "time_id",
    range(1, len(dim_time)+1)
)

print("Creando tabla de hechos...")

fact_sales = final_df.copy()

fact_sales = fact_sales.merge(
    dim_product[["product_id", "pcode"]],
    left_on="PCODE",
    right_on="pcode",
    how="left"
)

fact_sales = fact_sales.merge(
    dim_customer,
    left_on="CUSTOMER",
    right_on="customer_name",
    how="left"
)

fact_sales = fact_sales.merge(
    dim_category,
    left_on="CATALOG",
    right_on="category_name",
    how="left"
)

fact_sales = fact_sales.merge(
    dim_time,
    left_on="DATE",
    right_on="full_date",
    how="left"
)

fact_sales = fact_sales[
    [
        "product_id",
        "customer_id",
        "time_id",
        "category_id",
        "QTY",
        "PRICE",
        "COST",
        "TOTAL_SALES"
    ]
]

fact_sales.columns = [
    "product_id",
    "customer_id",
    "time_id",
    "category_id",
    "qty",
    "price",
    "cost",
    "total_sales"
]

fact_sales.insert(
    0,
    "sale_id",
    range(1, len(fact_sales)+1)
)
fact_sales["sale_id"] = fact_sales["sale_id"].astype(int)
fact_sales["product_id"] = fact_sales["product_id"].astype(int)
fact_sales["customer_id"] = fact_sales["customer_id"].astype(int)
fact_sales["time_id"] = fact_sales["time_id"].astype(int)
fact_sales["category_id"] = fact_sales["category_id"].astype(int)
fact_sales["qty"] = fact_sales["qty"].astype(int)

print("Exportando CSV...")

dim_product.to_csv(
    "dim_product.csv",
    index=False
)

dim_customer.to_csv(
    "dim_customer.csv",
    index=False
)

dim_category.to_csv(
    "dim_category.csv",
    index=False
)

dim_time.to_csv(
    "dim_time.csv",
    index=False
)

fact_sales.to_csv(
    "fact_sales.csv",
    index=False
)

print("CSV exportados correctamente")

print("\nFACT SALES")
print(fact_sales.head())

print("\nDIM PRODUCT")
print(dim_product.head())

print("\nDIM CUSTOMER")
print(dim_customer.head())

print("\nDIM CATEGORY")
print(dim_category.head())

print("\nDIM TIME")
print(dim_time.head())

print("\nProceso ETL finalizado correctamente")
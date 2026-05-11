import pandas as pd

web = pd.read_csv(
    "data/Web_orders.txt",
    sep=";",
    skiprows=1,
    header=None,
    names=["ID", "INV", "PCODE", "DATE", "CATALOG", "QTY", "custnum"]
)

catalog = pd.read_csv("data/Catalog_Orders.txt")
products = pd.read_csv("data/products.txt")

print("\n" + "="*60)
print(" INFORMACION GENERAL DE LOS DATASETS ")
print("="*60)

print("\n[WEB DATASET]")
print(web.info())

print("\n[CATALOG DATASET]")
print(catalog.info())

print("\n[PRODUCTS DATASET]")
print(products.info())

print("\n" + "="*60)
print(" TIPOS DE DATOS ")
print("="*60)

print("\nWEB")
print(web.dtypes)

print("\nCATALOG")
print(catalog.dtypes)

print("\n" + "="*60)
print(" ESTADISTICAS BASICAS ")
print("="*60)

print(web.describe())

print("\n" + "="*60)
print(" VALORES UNICOS EN CATALOG ")
print("="*60)

print(web["CATALOG"].unique())

print("\n" + "="*60)
print(" FRECUENCIA DE VALORES EN CATALOG ")
print("="*60)

print(web["CATALOG"].value_counts())

print("\n" + "="*60)
print(" ERRORES EN CATALOG ")
print("="*60)

errores_catalog = web[
    ~web["CATALOG"].isin([
        "Pets", "Toys", "Sports", "Gardening"
    ])
]

print(errores_catalog.to_string())

print("\n" + "="*60)
print(" ERRORES EN PCODE ")
print("="*60)

errores_pcode = web[
    web["PCODE"].str.contains("O", na=False)
]

print(errores_pcode.to_string())

print("\n" + "="*60)
print(" VALORES NULOS ")
print("="*60)

print(web.isnull().sum())

print("\n" + "="*60)
print(" FECHAS INVALIDAS ")
print("="*60)

web["DATE"] = pd.to_datetime(
    web["DATE"],
    errors="coerce",
    dayfirst=True
)

print(web[web["DATE"].isnull()].to_string())

print("\n" + "="*60)
print(" PRIMEROS 10 REGISTROS ")
print("="*60)

print(web.head(10).to_string())
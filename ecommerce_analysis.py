import sys
import pandas as pd

print(sys.executable)
print("Pandas version:", pd.__version__)

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("NumPy:", np.__version__)
print("Matplotlib:", plt.matplotlib.__version__)
print("Seaborn:", sns.__version__)

import warnings
warnings.filterwarnings("ignore")

print("All required libraries imported successfully!")

import os

print("Current working directory:")
print(os.getcwd())

print("\nFiles and folders here:")
print(os.listdir())

import os

print(os.listdir("data"))

file_path = "data/ecommerce_customer_behavior_dataset.csv"

df = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print("Shape:", df.shape)
df.head()

print("Column Names and Data Types:")
df.info()

missing_values = df.isnull().sum()

print("Missing Values in Each Column:")
print(missing_values)

print("\nTotal Missing Values:", missing_values.sum())

duplicate_count = df.duplicated().sum()

print("Total Duplicate Rows:", duplicate_count)

print("Total Order IDs:", df["Order_ID"].count())
print("Unique Order IDs:", df["Order_ID"].nunique())
print("Duplicate Order IDs:", df["Order_ID"].duplicated().sum())

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

print("Date Data Type:", df["Date"].dtype)
print("Invalid Dates:", df["Date"].isna().sum())

numeric_columns = [
    "Age", "Unit_Price", "Quantity",
    "Discount_Amount", "Total_Amount",
    "Session_Duration_Minutes", "Pages_Viewed",
    "Delivery_Time_Days", "Customer_Rating"
]

for column in numeric_columns:
    print(f"{column}: {(df[column] < 0).sum()} negative values")

    df[numeric_columns].describe().round(2)

    print("Customer ratings above 5:")
    print(sorted(df.loc[df["Customer_Rating"] > 5, "Customer_Rating"].unique()))

    print("\nNumber of records above 5:")
    print((df["Customer_Rating"] > 5).sum())

    print(df[numeric_columns].columns.tolist())
    print("\nCustomer Rating values:")
    print(sorted(df["Customer_Rating"].unique()))
    print("\nCustomer Rating maximum:")
    print(df["Customer_Rating"].max())
    # %%

categorical_columns = [
    "Gender",
    "City",
    "Product_Category",
    "Payment_Method",
    "Device_Type",
    "Is_Returning_Customer"
]

for column in categorical_columns:
    print(f"\n{column}:")
    print(df[column].unique())

    print("Minimum Date:", df["Date"].min())
    print("Maximum Date:", df["Date"].max())
    print("Unique Dates:", df["Date"].nunique())

cleaning_summary = pd.DataFrame({
    "Check": [
        "Total Rows",
        "Total Columns",
        "Missing Values",
        "Duplicate Rows",
        "Duplicate Order IDs",
        "Invalid Dates",
        "Negative Numeric Values"
    ],
    "Result": [
        len(df),
        df.shape[1],
        df.isnull().sum().sum(),
        df.duplicated().sum(),
        df["Order_ID"].duplicated().sum(),
        df["Date"].isnull().sum(),
        (df[numeric_columns] < 0).sum().sum()
    ]
})

cleaning_summary

cleaned_file_path = "data/ecommerce_cleaned.csv"

df.to_csv(cleaned_file_path, index=False)

print("Cleaned dataset saved successfully!")
print("File path:", cleaned_file_path)

df_check = pd.read_csv("data/ecommerce_cleaned.csv")

print("Saved Dataset Shape:", df_check.shape)
print("Missing Values:", df_check.isnull().sum().sum())
print("Duplicate Rows:", df_check.duplicated().sum())

import mysql.connector

print("MySQL connector imported successfully!")

from getpass import getpass
import mysql.connector

mysql_password = getpass("Enter new capstone_user password: ")
print("Password received. Connecting to MySQL...")

conn = mysql.connector.connect(
    host="localhost",
    user="capstone_user",
    password=mysql_password,
    database="ecommerce_capstone2"
)

print("MySQL Connected Successfully!")

cursor = conn.cursor()
print("Cursor created successfully!")

import pandas as pd

df = pd.read_csv("data/ecommerce_cleaned.csv")

print("Dataset shape:", df.shape)
print(df.head())

cursor = conn.cursor()

print("Connection is ready:", conn.is_connected())

import pandas as pd

df["Date"] = pd.to_datetime(df["Date"]).dt.date

print("Date column converted:", df["Date"].dtype)
print("Rows ready to insert:", len(df))

import numpy as np
import pandas as pd

def convert_value(value):
    if pd.isna(value):
        return None
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating,)):
        return float(value)
    if isinstance(value, (np.bool_,)):
        return bool(value)
    return value

rows = [
    tuple(convert_value(value) for value in row)
    for row in df.itertuples(index=False, name=None)
]

print("Prepared rows:", len(rows))
print("Columns per row:", len(rows[0]))

insert_query = """
INSERT INTO ecommerce_customers (
    Order_ID, Customer_ID, Date, Age, Gender, City,
    Product_Category, Unit_Price, Quantity, Discount_Amount,
    Total_Amount, Payment_Method, Device_Type,
    Session_Duration_Minutes, Pages_Viewed,
    Is_Returning_Customer, Delivery_Time_Days, Customer_Rating
)
VALUES (
    %s, %s, %s, %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s, %s, %s, %s
)
"""

print("Insert query prepared successfully!")

# cursor.executemany(insert_query, rows)
# conn.commit()

print("Rows inserted:", cursor.rowcount)

import os

os.makedirs("charts", exist_ok=True)

print("Charts folder ready!")
print("Starting Chart 1...")

cursor.execute("""
    SELECT
        Product_Category,
        ROUND(SUM(Total_Amount), 2) AS Total_Revenue
    FROM ecommerce_customers
    GROUP BY Product_Category
    ORDER BY Total_Revenue DESC
""")

result = cursor.fetchall()
columns = [col[0] for col in cursor.description]

category_sales = pd.DataFrame(result, columns=columns)

print(category_sales.head())

import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10, 6))

sns.barplot(
    data=category_sales,
    x="Product_Category",
    y="Total_Revenue"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/chart_1_revenue_by_category.png", dpi=300, bbox_inches="tight")
plt.show()

cursor.execute("""
    SELECT
        City,
        ROUND(SUM(Total_Amount), 2) AS Total_Revenue
    FROM ecommerce_customers
    GROUP BY City
    ORDER BY Total_Revenue DESC
""")

result = cursor.fetchall()
columns = [col[0] for col in cursor.description]

city_sales = pd.DataFrame(result, columns=columns)

plt.figure(figsize=(10, 6))
sns.barplot(data=city_sales, x="City", y="Total_Revenue")

plt.title("Total Revenue by City")
plt.xlabel("City")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/chart_2_revenue_by_city.png", dpi=300, bbox_inches="tight")
plt.show()

cursor.execute("""
    SELECT
        Payment_Method,
        COUNT(*) AS Total_Orders
    FROM ecommerce_customers
    GROUP BY Payment_Method
    ORDER BY Total_Orders DESC
""")

result = cursor.fetchall()
columns = [col[0] for col in cursor.description]

payment_data = pd.DataFrame(result, columns=columns)

plt.figure(figsize=(9, 6))
sns.barplot(data=payment_data, x="Payment_Method", y="Total_Orders")

plt.title("Number of Orders by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/chart_3_payment_method.png", dpi=300, bbox_inches="tight")
plt.show()

cursor.execute("""
    SELECT
        Is_Returning_Customer,
        COUNT(*) AS Total_Orders
    FROM ecommerce_customers
    GROUP BY Is_Returning_Customer
""")

result = cursor.fetchall()
columns = [col[0] for col in cursor.description]

customer_data = pd.DataFrame(result, columns=columns)

customer_data["Customer_Type"] = customer_data[
    "Is_Returning_Customer"
].map({1: "Returning Customer", 0: "New Customer"})

plt.figure(figsize=(7, 6))
sns.barplot(
    data=customer_data,
    x="Customer_Type",
    y="Total_Orders"
)

plt.title("Orders by Customer Type")
plt.xlabel("Customer Type")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/chart_4_customer_type.png", dpi=300, bbox_inches="tight")
plt.show()

cursor.execute("""
    SELECT
        Product_Category,
        ROUND(AVG(Customer_Rating), 2) AS Average_Rating
    FROM ecommerce_customers
    GROUP BY Product_Category
    ORDER BY Average_Rating DESC
""")

result = cursor.fetchall()
columns = [col[0] for col in cursor.description]

rating_data = pd.DataFrame(result, columns=columns)

plt.figure(figsize=(10, 6))
sns.barplot(
    data=rating_data,
    x="Product_Category",
    y="Average_Rating"
)

plt.title("Average Customer Rating by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Rating")
plt.ylim(0, 5)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/chart_5_average_rating.png", dpi=300, bbox_inches="tight")
plt.show()

cursor.execute("""
    SELECT
        Product_Category,
        COUNT(*) AS Total_Orders
    FROM ecommerce_customers
    GROUP BY Product_Category
    ORDER BY Total_Orders DESC
""")

result = cursor.fetchall()
columns = [col[0] for col in cursor.description]

order_category_data = pd.DataFrame(result, columns=columns)

plt.figure(figsize=(10, 6))
sns.barplot(
    data=order_category_data,
    x="Product_Category",
    y="Total_Orders"
)

plt.title("Number of Orders by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/chart_6_orders_by_category.png", dpi=300, bbox_inches="tight")
plt.show()

cursor.execute("""
    SELECT
        City,
        ROUND(AVG(Delivery_Time_Days), 2) AS Average_Delivery_Days
    FROM ecommerce_customers
    GROUP BY City
    ORDER BY Average_Delivery_Days ASC
""")

result = cursor.fetchall()
columns = [col[0] for col in cursor.description]

delivery_data = pd.DataFrame(result, columns=columns)

plt.figure(figsize=(10, 6))
sns.barplot(
    data=delivery_data,
    x="City",
    y="Average_Delivery_Days"
)

plt.title("Average Delivery Time by City")
plt.xlabel("City")
plt.ylabel("Average Delivery Time (Days)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/chart_7_delivery_time_by_city.png", dpi=300, bbox_inches="tight")
plt.show()

cursor.execute("""
    SELECT
        Device_Type,
        COUNT(*) AS Total_Orders
    FROM ecommerce_customers
    GROUP BY Device_Type
    ORDER BY Total_Orders DESC
""")

result = cursor.fetchall()
columns = [col[0] for col in cursor.description]

device_data = pd.DataFrame(result, columns=columns)

plt.figure(figsize=(8, 6))
sns.barplot(
    data=device_data,
    x="Device_Type",
    y="Total_Orders"
)

plt.title("Number of Orders by Device Type")
plt.xlabel("Device Type")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/chart_8_orders_by_device.png", dpi=300, bbox_inches="tight")
plt.show()

import os

chart_files = os.listdir("charts")

print("Total saved charts:", len(chart_files))
print(chart_files)

import importlib.util

print("python-docx:", importlib.util.find_spec("docx") is not None)
print("markdown:", importlib.util.find_spec("markdown") is not None)

import docx
import markdown

print("python-docx ready!")
print("markdown ready!")

from pathlib import Path

report_path = Path("reports/Ecommerce_Capstone2_Report.md")

print("Report file exists:", report_path.exists())
print("Report path:", report_path.resolve())

from pathlib import Path

chart_folder = Path("charts")

for i in range(1, 9):
    matches = list(chart_folder.glob(f"chart_{i}_*.png"))
    print(f"Chart {i}:", matches[0].exists() if matches else "Not found")

print("\nReport Preview:")
with open(report_path, "r", encoding="utf-8") as file:
    for line in range(15):
        print(repr(file.readline()))

print("\nPython script completed successfully!")

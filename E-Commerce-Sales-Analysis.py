from pathlib import Path

dataset_folder = Path("datasets")
for file in dataset_folder.iterdir():
    print(file.name)

    import pandas as pd

    print("Pandas version:", pd.__version__)
orders = pd.read_excel("datasets/Ecommerce_Orders_Data_Analysis.xlsx")
print(orders.head())
print("Dataset Shape:", orders.shape)
print(orders.columns.tolist())
print(orders.isnull().sum())
print("Duplicate Orders:", orders.duplicated(subset="order_id").sum())
print(orders["order_status"].value_counts())
print((orders["order_status"].value_counts(normalize=True) * 100).round(2))
orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])

monthly_orders = orders.groupby(
    orders["order_purchase_timestamp"].dt.to_period("M")
).size()

print(monthly_orders)
monthly_orders.plot(kind="line", figsize=(12, 5), title="Monthly Orders Trend")
import matplotlib.pyplot as plt

plt.show()
payments = pd.read_excel("datasets/olist_order_payments_dataset.xlsx")
print(payments.head())
print("Payments Dataset Shape:", payments.shape)
print(payments.columns.tolist())
print(payments.isnull().sum())
print("Duplicate Rows:", payments.duplicated().sum())
print(payments["payment_type"].value_counts())
print(payments.groupby("payment_type")["payment_value"].sum())
print(payments.groupby("payment_type")["payment_value"].mean())
payment_insights = payments.groupby("payment_type").agg(
    Number_of_Payments=("payment_value", "count"),
    Total_Payment_Value=("payment_value", "sum"),
    Average_Payment_Value=("payment_value", "mean")
)

print(payment_insights)
import matplotlib.pyplot as plt

payment_counts = payments["payment_type"].value_counts()

payment_counts.plot(kind="bar", figsize=(8, 5), title="Payments by Payment Type")

plt.xlabel("Payment Type")
plt.ylabel("Number of Payments")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
payment_insights.to_csv("Payment_Analysis_Results.csv")
# Merge Orders and Payments datasets

merged_data = pd.merge(
    orders,
    payments,
    on="order_id",
    how="inner"
)

print("Merged Dataset Shape:", merged_data.shape)
print(merged_data.head())
print("Merged Data Missing Values:")
print(merged_data.isnull().sum())

print("Merged Data Duplicate Rows:", merged_data.duplicated().sum())
merged_data.to_csv("Merged_Ecommerce_Data.csv", index=False)

print("Merged dataset saved successfully!")
# Load Order Items Dataset

order_items = pd.read_csv("datasets/olist_order_items_dataset.csv")

print(order_items.head())
print("Order Items Dataset Shape:", order_items.shape)
print(order_items.columns.tolist())
print("Missing Values:")
print(order_items.isnull().sum())

print("Duplicate Rows:", order_items.duplicated().sum())

print("Dataset Information:")
print(order_items.info())

print("Statistical Summary:")
print(order_items.describe())
# ORDER ITEMS BUSINESS ANALYSIS

# 1. Overall Business Metrics
print("\n--- ORDER ITEMS BUSINESS METRICS ---")

print("Total Order Items:", len(order_items))
print("Unique Orders:", order_items["order_id"].nunique())
print("Unique Products:", order_items["product_id"].nunique())
print("Unique Sellers:", order_items["seller_id"].nunique())

print("Total Product Revenue:", round(order_items["price"].sum(), 2))
print("Total Freight Value:", round(order_items["freight_value"].sum(), 2))

print("Average Product Price:", round(order_items["price"].mean(), 2))
print("Average Freight Value:", round(order_items["freight_value"].mean(), 2))


# 2. Top 10 Products
top_products = order_items.groupby("product_id").agg(
    Total_Items=("order_item_id", "count"),
    Total_Revenue=("price", "sum")
).sort_values("Total_Items", ascending=False).head(10)

print("\n--- TOP 10 PRODUCTS ---")
print(top_products)


# 3. Top 10 Sellers
top_sellers = order_items.groupby("seller_id").agg(
    Total_Items=("order_item_id", "count"),
    Total_Revenue=("price", "sum")
).sort_values("Total_Revenue", ascending=False).head(10)

print("\n--- TOP 10 SELLERS ---")
print(top_sellers)


# 4. Save Analysis Results
top_products.to_csv("Top_10_Products.csv")
top_sellers.to_csv("Top_10_Sellers.csv")

print("\nOrder Items Analysis Completed Successfully!")

# ==================================
# PRODUCTS DATASET ANALYSIS
# ==================================

products = pd.read_csv("datasets/olist_products_dataset.csv")

# 1. Dataset Overview
print("\n--- PRODUCTS DATASET OVERVIEW ---")
print(products.head())
print("Dataset Shape:", products.shape)
print("Columns:", products.columns.tolist())

# 2. Data Quality Check
print("\n--- MISSING VALUES ---")
print(products.isnull().sum())

print("\nDuplicate Rows:", products.duplicated().sum())
print("Duplicate Product IDs:", products["product_id"].duplicated().sum())

print("\n--- DATASET INFORMATION ---")
products.info()

# 3. Statistical Summary
print("\n--- STATISTICAL SUMMARY ---")
print(products.describe())

# 4. Product Category Analysis
print("\n--- TOP 10 PRODUCT CATEGORIES ---")
category_counts = products["product_category_name"].value_counts().head(10)
print(category_counts)

# 5. Product Details
print("\n--- PRODUCT METRICS ---")
print("Total Products:", products["product_id"].nunique())
print("Total Categories:", products["product_category_name"].nunique())
print("Average Product Weight:", round(products["product_weight_g"].mean(), 2), "grams")
print("Average Product Photos:", round(products["product_photos_qty"].mean(), 2))

# 6. Save Analysis Results
category_counts.to_csv("Top_10_Product_Categories.csv")

products.to_csv("Products_Cleaned_Data.csv", index=False)

print("\nProducts Analysis Completed Successfully!")
# ==================================
# CUSTOMERS DATASET ANALYSIS
# ==================================

customers = pd.read_csv("datasets/olist_customers_dataset.csv")

# 1. Dataset Overview
print("\n--- CUSTOMERS DATASET OVERVIEW ---")
print(customers.head())
print("Dataset Shape:", customers.shape)
print("Columns:", customers.columns.tolist())

# 2. Data Quality Check
print("\n--- MISSING VALUES ---")
print(customers.isnull().sum())

print("\nDuplicate Rows:", customers.duplicated().sum())

print("Duplicate Customer IDs:",
      customers["customer_id"].duplicated().sum())

# 3. Dataset Information
print("\n--- DATASET INFORMATION ---")
customers.info()

# 4. Customer Metrics
print("\n--- CUSTOMER BUSINESS METRICS ---")
print("Total Customer Records:", len(customers))
print("Unique Customers:", customers["customer_unique_id"].nunique())
print("Total Cities:", customers["customer_city"].nunique())
print("Total States:", customers["customer_state"].nunique())

# 5. Top 10 Customer Cities
top_cities = customers["customer_city"].value_counts().head(10)

print("\n--- TOP 10 CUSTOMER CITIES ---")
print(top_cities)

# 6. State-wise Customer Analysis
state_analysis = customers["customer_state"].value_counts()

print("\n--- STATE-WISE CUSTOMER COUNT ---")
print(state_analysis)

# 7. Save Analysis Results
top_cities.to_csv("Top_10_Customer_Cities.csv")
state_analysis.to_csv("Customer_State_Analysis.csv")

customers.to_csv("Customers_Analysis_Data.csv", index=False)

print("\nCustomers Analysis Completed Successfully!")
# ==================================
# SELLERS DATASET ANALYSIS
# ==================================

sellers = pd.read_csv("datasets/olist_sellers_dataset.csv")

# 1. Dataset Overview
print("\n--- SELLERS DATASET OVERVIEW ---")
print(sellers.head())
print("Dataset Shape:", sellers.shape)
print("Columns:", sellers.columns.tolist())

# 2. Data Quality Check
print("\n--- MISSING VALUES ---")
print(sellers.isnull().sum())

print("\nDuplicate Rows:", sellers.duplicated().sum())
print("Duplicate Seller IDs:", sellers["seller_id"].duplicated().sum())

# 3. Dataset Information
print("\n--- DATASET INFORMATION ---")
sellers.info()

# 4. Seller Business Metrics
print("\n--- SELLER BUSINESS METRICS ---")
print("Total Sellers:", len(sellers))
print("Unique Sellers:", sellers["seller_id"].nunique())
print("Total Seller Cities:", sellers["seller_city"].nunique())
print("Total Seller States:", sellers["seller_state"].nunique())

# 5. Top 10 Seller Cities
top_seller_cities = sellers["seller_city"].value_counts().head(10)

print("\n--- TOP 10 SELLER CITIES ---")
print(top_seller_cities)

# 6. State-wise Seller Analysis
seller_state_analysis = sellers["seller_state"].value_counts()

print("\n--- SELLER STATE ANALYSIS ---")
print(seller_state_analysis)

# 7. Save Results
top_seller_cities.to_csv("Top_10_Seller_Cities.csv")
seller_state_analysis.to_csv("Seller_State_Analysis.csv")

sellers.to_csv("Sellers_Analysis_Data.csv", index=False)

print("\nSellers Analysis Completed Successfully!")
# ==================================
# GEOLOCATION DATASET ANALYSIS
# ==================================

geolocation = pd.read_csv("datasets/olist_geolocation_dataset.csv")

# 1. Dataset Overview
print("\n--- GEOLOCATION DATASET OVERVIEW ---")
print(geolocation.head())
print("Dataset Shape:", geolocation.shape)
print("Columns:", geolocation.columns.tolist())

# 2. Data Quality Check
print("\n--- MISSING VALUES ---")
print(geolocation.isnull().sum())

print("\nDuplicate Rows:", geolocation.duplicated().sum())

# 3. Dataset Information
print("\n--- DATASET INFORMATION ---")
geolocation.info()

# 4. Statistical Summary
print("\n--- STATISTICAL SUMMARY ---")
print(geolocation.describe())

# 5. Location Business Metrics
print("\n--- GEOLOCATION BUSINESS METRICS ---")
print("Total Geolocation Records:", len(geolocation))
print("Unique Zip Codes:", geolocation["geolocation_zip_code_prefix"].nunique())
print("Unique Cities:", geolocation["geolocation_city"].nunique())
print("Unique States:", geolocation["geolocation_state"].nunique())

# 6. Top 10 Cities
top_geo_cities = geolocation["geolocation_city"].value_counts().head(10)

print("\n--- TOP 10 GEOLOCATION CITIES ---")
print(top_geo_cities)

# 7. State-wise Location Analysis
geo_state_analysis = geolocation["geolocation_state"].value_counts()

print("\n--- STATE-WISE GEOLOCATION RECORDS ---")
print(geo_state_analysis)

# 8. Save Results
top_geo_cities.to_csv("Top_10_Geolocation_Cities.csv")
geo_state_analysis.to_csv("Geolocation_State_Analysis.csv")

print("\nGeolocation Analysis Completed Successfully!")
# GEOLOCATION COORDINATE VALIDATION

print("\n--- COORDINATE VALIDATION ---")

invalid_coordinates = geolocation[
    (geolocation["geolocation_lat"] < -34) |
    (geolocation["geolocation_lat"] > 6) |
    (geolocation["geolocation_lng"] < -75) |
    (geolocation["geolocation_lng"] > -30)
]

print("Invalid Coordinate Records:", len(invalid_coordinates))

print("\nSample Invalid Coordinates:")
print(invalid_coordinates.head(10))

print("\nExact Duplicate Records:",
      geolocation.duplicated().sum())

print("\nUnique Zip Codes:",
      geolocation["geolocation_zip_code_prefix"].nunique())
print("\n--- ALL 31 FLAGGED COORDINATES ---")

print(
    invalid_coordinates[
        [
            "geolocation_zip_code_prefix",
            "geolocation_lat",
            "geolocation_lng",
            "geolocation_city",
            "geolocation_state"
        ]
    ].to_string(index=False)
)
# Brazil approximate coordinate boundaries
geolocation["coordinate_status"] = "Valid"

invalid_mask = (
    (geolocation["geolocation_lat"] < -34) |
    (geolocation["geolocation_lat"] > 6) |
    (geolocation["geolocation_lng"] < -74) |
    (geolocation["geolocation_lng"] > -34)
)

geolocation.loc[invalid_mask, "coordinate_status"] = "Invalid"

# Count valid and invalid records
print("\n--- COORDINATE VALIDATION SUMMARY ---")
print(geolocation["coordinate_status"].value_counts())

# Create separate valid dataset
geolocation_valid = geolocation[
    geolocation["coordinate_status"] == "Valid"
].copy()

# Export validated data
geolocation_valid.to_csv(
    "Geolocation_Validated_Data.csv",
    index=False
)

print("\nValidated Dataset Shape:", geolocation_valid.shape)
print("Validated data exported successfully!")
print("\n--- ALL 42 FLAGGED COORDINATES ---")

print(
    geolocation[
        geolocation["coordinate_status"] == "Invalid"
    ][
        [
            "geolocation_zip_code_prefix",
            "geolocation_lat",
            "geolocation_lng",
            "geolocation_city",
            "geolocation_state"
        ]
    ].to_string(index=False)
)
# Corrected coordinate validation

invalid_mask = (
    (geolocation["geolocation_lat"] < -34) |
    (geolocation["geolocation_lat"] > 6) |
    (geolocation["geolocation_lng"] < -75) |
    (geolocation["geolocation_lng"] > -30)
)

geolocation["coordinate_status"] = "Valid"

geolocation.loc[invalid_mask, "coordinate_status"] = "Flagged"

print("\n--- CORRECTED COORDINATE VALIDATION ---")
print(geolocation["coordinate_status"].value_counts())

# Separate flagged records
flagged_coordinates = geolocation[
    geolocation["coordinate_status"] == "Flagged"
]

print("\nFlagged Records:", len(flagged_coordinates))

# Save the validated working dataset
geolocation.to_csv(
    "Geolocation_Coordinate_Validation.csv",
    index=False
)

print("\nCoordinate validation file saved successfully!")
print("\n--- DUPLICATE RECORD ANALYSIS ---")

print("Total Records:", len(geolocation))

print(
    "Exact Duplicate Records:",
    geolocation.duplicated().sum()
)

print(
    "Unique ZIP Codes:",
    geolocation["geolocation_zip_code_prefix"].nunique()
)

print(
    "Unique Cities:",
    geolocation["geolocation_city"].nunique()
)
zip_analysis = geolocation.groupby(
    "geolocation_zip_code_prefix"
).agg(
    Total_Records=("geolocation_zip_code_prefix", "count"),
    Unique_Latitudes=("geolocation_lat", "nunique"),
    Unique_Longitudes=("geolocation_lng", "nunique")
).reset_index()

print("\n--- ZIP CODE ANALYSIS ---")
print(zip_analysis.head(10))

print("\nTotal ZIP Codes:", len(zip_analysis))

print(
    "\nZIP Codes with Multiple Coordinates:",
    len(zip_analysis[
        (zip_analysis["Unique_Latitudes"] > 1) |
        (zip_analysis["Unique_Longitudes"] > 1)
    ])
)

zip_analysis.to_csv("Geolocation_ZIP_Analysis.csv", index=False)

print("\nZIP analysis saved successfully!")
zip_location = geolocation.groupby(
    "geolocation_zip_code_prefix"
).agg(
    Average_Latitude=("geolocation_lat", "mean"),
    Average_Longitude=("geolocation_lng", "mean"),
    City=("geolocation_city", "first"),
    State=("geolocation_state", "first")
).reset_index()

print("\n--- ZIP CODE LOCATION SUMMARY ---")
print(zip_location.head(10))

print("\nTotal ZIP Locations:", len(zip_location))

zip_location.to_csv(
    "Geolocation_ZIP_Location_Summary.csv",
    index=False
)

print("\nZIP location summary saved successfully!")
zip_location = geolocation.groupby(
    "geolocation_zip_code_prefix"
).agg(
    Average_Latitude=("geolocation_lat", "mean"),
    Average_Longitude=("geolocation_lng", "mean"),
    City=("geolocation_city", "first"),
    State=("geolocation_state", "first")
).reset_index()

print("\n--- ZIP CODE LOCATION SUMMARY ---")
print(zip_location.head(10))

print("\nTotal ZIP Locations:", len(zip_location))

zip_location.to_csv(
    "Geolocation_ZIP_Location_Summary.csv",
    index=False
)

print("\nZIP location summary saved successfully!")
# Keep only records marked as Valid
valid_geolocation = geolocation[
    geolocation["coordinate_status"] == "Valid"
].copy()

# Aggregate location data by ZIP code
zip_location = valid_geolocation.groupby(
    "geolocation_zip_code_prefix"
).agg(
    Average_Latitude=("geolocation_lat", "mean"),
    Average_Longitude=("geolocation_lng", "mean"),
    City=("geolocation_city", "first"),
    State=("geolocation_state", "first")
).reset_index()

# Display results
print("\n--- FINAL ZIP LOCATION SUMMARY ---")
print(zip_location.head(10))

print("\nTotal ZIP Locations:", len(zip_location))

# Export final file
zip_location.to_csv(
    "Geolocation_ZIP_Location_Summary.csv",
    index=False
)

print("\nFinal ZIP location file saved successfully!")
# REVIEWS DATASET ANALYSIS

reviews = pd.read_csv(
    "datasets/olist_order_reviews_dataset.csv"
)

print("\n--- REVIEWS DATASET ---")

print("\nFirst 5 Records:")
print(reviews.head())

print("\nDataset Shape:")
print(reviews.shape)

print("\nColumn Names:")
print(reviews.columns.tolist())

print("\nMissing Values:")
print(reviews.isnull().sum())

print("\nDuplicate Records:")
print(reviews.duplicated().sum())

print("\nDataset Information:")
reviews.info()
print("\n--- REVIEW SCORE ANALYSIS ---")

print("\nRating Counts:")
print(reviews["review_score"].value_counts().sort_index())

print("\nRating Percentages:")
print(
    reviews["review_score"]
    .value_counts(normalize=True)
    .sort_index()
    .mul(100)
    .round(2)
)

print("\nAverage Review Score:")
print(reviews["review_score"].mean())

print("\nMinimum Review Score:")
print(reviews["review_score"].min())

print("\nMaximum Review Score:")
print(reviews["review_score"].max())
print("\n--- CUSTOMER SATISFACTION ANALYSIS ---")

reviews["satisfaction"] = reviews["review_score"].apply(
    lambda x: "Positive" if x >= 4
    else "Neutral" if x == 3
    else "Negative"
)

print(reviews["satisfaction"].value_counts())

print("\nSatisfaction Percentages:")
print(
    reviews["satisfaction"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)
satisfaction_counts = reviews["satisfaction"].value_counts()

satisfaction_counts.plot(
    kind="bar",
    title="Customer Satisfaction Analysis",
    xlabel="Satisfaction",
    ylabel="Number of Reviews",
    rot=0
)

plt.tight_layout()
plt.show()
review_insights = pd.DataFrame({
    "Metric": [
        "Total Reviews",
        "Average Review Score",
        "5 Star Reviews",
        "Positive Reviews",
        "Neutral Reviews",
        "Negative Reviews"
    ],
    "Value": [
        len(reviews),
        round(reviews["review_score"].mean(), 2),
        (reviews["review_score"] == 5).sum(),
        (reviews["satisfaction"] == "Positive").sum(),
        (reviews["satisfaction"] == "Neutral").sum(),
        (reviews["satisfaction"] == "Negative").sum()
    ]
})

print(review_insights)

review_insights.to_csv(
    "Review_Analysis_Results.csv",
    index=False
)

print("Review analysis results saved successfully!")
# PRODUCT CATEGORY TRANSLATION ANALYSIS

category_translation = pd.read_csv(
    "datasets/product_category_name_translation.csv"
)

print("\n--- PRODUCT CATEGORY TRANSLATION ---")

print("\nFirst 5 Records:")
print(category_translation.head())

print("\nDataset Shape:")
print(category_translation.shape)

print("\nColumn Names:")
print(category_translation.columns.tolist())

print("\nMissing Values:")
print(category_translation.isnull().sum())

print("\nDuplicate Records:")
print(category_translation.duplicated().sum())

print("\nDataset Information:")
category_translation.info()
# MERGE PRODUCTS WITH CATEGORY TRANSLATION

products_with_category = pd.merge(
    products,
    category_translation,
    on="product_category_name",
    how="left"
)

print("\n--- CATEGORY TRANSLATION MERGE ---")

print("Original Products Shape:", products.shape)

print("Merged Products Shape:", products_with_category.shape)

print("\nMissing English Categories:")
print(
    products_with_category[
        "product_category_name_english"
    ].isnull().sum()
)

print("\nTranslated Categories:")
print(
    products_with_category[
        "product_category_name_english"
    ].nunique()
)

print("\nSample Translated Records:")
print(
    products_with_category[
        ["product_category_name",
         "product_category_name_english"]
    ].head(10)
)
print("\n--- UNMATCHED CATEGORY ANALYSIS ---")

unmatched_categories = products_with_category[
    products_with_category["product_category_name_english"].isnull()
]

print("Unmatched Records:", len(unmatched_categories))

print("\nUnmatched Portuguese Categories:")
print(
    unmatched_categories["product_category_name"]
    .value_counts(dropna=False)
)

print("\nMerged Dataset Shape:")
print(products_with_category.shape)
products_with_category["product_category_name_english"] = (
    products_with_category["product_category_name_english"]
    .fillna("Not Available")
)

products_with_category.loc[
    products_with_category["product_category_name"].isnull(),
    "product_category_name_english"
] = "Unknown Category"

print("\n--- FINAL CATEGORY STATUS ---")

print(
    products_with_category[
        "product_category_name_english"
    ].value_counts().tail(5)
)

print("\nRemaining Missing English Categories:")
print(
    products_with_category[
        "product_category_name_english"
    ].isnull().sum()
)
products_with_category.to_csv(
    "Products_Category_Translated.csv",
    index=False
)

print("Translated Product Dataset Saved Successfully!")

print("Final Dataset Shape:", products_with_category.shape)
































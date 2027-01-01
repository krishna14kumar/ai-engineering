import pandas as pd;
data_set = pd.read_csv('orders_messy.csv', index_col='order_id');
# print(data_set)
# print(data_set.to_string())
# print(data_set.loc[5089:5127:2]);

# print(data_set["category"].dropna().unique())

# filtered_data = data_set[(data_set['payment_method']=="PayPal")]
# print(len(filtered_data))

# payment = data_set["payment_method"].str.strip().str.lower()
# category = data_set["category"].str.strip().str.lower()
# filtered_data = data_set[(payment == "paypal") & (category == "clothing")]
# print(filtered_data);


# # 1) Remove duplicate rows
# print(data_set[data_set.duplicated(keep=False)])

# data_set = data_set.drop_duplicates()
# print(len(data_set))


# # 2) Extra spaces and mixed capitals (sales, SALES, Sales)
# for col in ["category", "status"]:
#     data_set[col] = data_set[col].str.strip().str.title()
#     print(data_set)

# # 3) Wrong formats: $ and commas in numbers, different date formats, Y/N mixed with Yes/No
# data_set["total"] = (
#     data_set["total"]
#     .str.replace("$", "", regex=False)
#     .str.replace(",", "", regex=False)
#     .astype(float)
# )

# data_set["order_date"] = pd.to_datetime(data_set["order_date"], format="mixed")

# yes_no = {"y": "Yes", "yes": "Yes", "YES": "Yes", "n": "No", "no": "No", "NO": "No"}
# data_set["column_name"] = data_set["column_name"].str.strip().str.lower().map(yes_no)

# print(data_set)

# 4) 
bad_qty = (data_set["quantity"] <= 0)
print(data_set.loc[bad_qty, ["product", "quantity", "unit_price", "total"]])

# 5) Blank values: fill them, and add a comment on why you chose that method

# Payment_method is empty filling it with Not available
data_set["payment_method"] = data_set["payment_method"].fillna("NA")

# discount is blank in few rows, so comparing it with unit price and quantity and manually calculating the discount and filling the discount percentage.
total = (
    data_set["total"].astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
gross = data_set["quantity"] * data_set["unit_price"]
missing_discount = data_set["discount_pct"].isna()
data_set.loc[missing_discount, "discount_pct"] = ((1 - total / gross) * 100).round()

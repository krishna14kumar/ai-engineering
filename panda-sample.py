import pandas as pd;
data_set = pd.read_csv('orders_messy.csv', index_col='order_id');
# print(data_set)
# print(data_set.to_string())
# print(data_set.loc[5089:5127:2]);

print(data_set["category"].dropna().unique())

filtered_data = data_set[(data_set['payment_method']=="PayPal")]
print(len(filtered_data))

payment = data_set["payment_method"].str.strip().str.lower()
category = data_set["category"].str.strip().str.lower()
filtered_data = data_set[(payment == "paypal") & (category == "clothing")]
print(filtered_data)

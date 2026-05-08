import os
import json
import pandas as pd
import mysql.connector

# MySQL Connection

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",   # your MySQL password
    database="phonepe"
)

cursor = connection.cursor()

# Path to PhonePe Pulse Dataset
path = "pulse-master/pulse/data/aggregated/transaction/country/india/state/"

states = os.listdir(path)

data = []

for state in states:
    current_path = path + state + "/"
    years = os.listdir(current_path)

    for year in years:
        year_path = current_path + year + "/"
        files = os.listdir(year_path)

        for file in files:
            with open(year_path + file, "r") as f:
                content = json.load(f)

                try:
                    for item in content["data"]["transactionData"]:
                        transaction_type = item["name"]

                        for payment in item["paymentInstruments"]:
                            transaction_count = payment["count"]
                            transaction_amount = payment["amount"]

                            data.append([
                                state,
                                int(year),
                                int(file.strip(".json")),
                                transaction_type,
                                transaction_count,
                                transaction_amount
                            ])
                except:
                    pass

# Create DataFrame

df = pd.DataFrame(data, columns=[
    "state",
    "year",
    "quarter",
    "transaction_type",
    "transaction_count",
    "transaction_amount"
])

print(df.head())

# Insert into MySQL

for i, row in df.iterrows():
    sql = """
    INSERT INTO aggregated_transaction
    (
        state,
        year,
        quarter,
        transaction_type,
        transaction_count,
        transaction_amount
    )
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(sql, tuple(row))

connection.commit()

print("Data inserted successfully into MySQL!")

cursor.close()
connection.close()
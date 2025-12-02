
# %%
import sqlite3
import pandas as pd


# %%
csv_customer = pd.read_csv("oth_data/customer.csv", sep = ";", encoding='latin-1')
csv_plant = pd.read_csv("oth_data/plant.csv", sep = ";", encoding='latin-1')
csv_shipment = pd.read_csv("oth_data/shipment.csv", sep = ";", encoding='latin-1')


# %%
con = sqlite3.connect('oth_shpm.db')


# %%
csv_customer.to_sql("customer", con, if_exists="replace", index=False)
csv_plant.to_sql("plant", con, if_exists="replace", index=False)
csv_shipment.to_sql("shipment", con, if_exists="replace", index=False)


# %%
def get_data():
    con = sqlite3.connect('oth_shpm.db')

    customer = pd.read_sql_query("SELECT * FROM customer", con)
    plant = pd.read_sql_query("SELECT * FROM plant", con)
    shipment = pd.read_sql_query("SELECT * FROM shipment", con)

    con.close()

    return customer, plant, shipment


customer, plant, shipment = get_data()


# %%
con.close()
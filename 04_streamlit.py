# %%
import streamlit as st
import pandas as pd
import plotnine as p9
from create_db import get_data


st.set_page_config(page_title="OTH-AKI", layout="wide", page_icon="🤖")


# %%
st.write("# 🤖 OTH: Anwendungsorientierte KI & KI Literacy")

st.write("## Step 1: Get Data")
customer, plant, shipment = get_data()

st.dataframe(customer)


st.write("## Step 2: Prepare Data")
shpm = (
    shipment
    .merge(customer, left_on="Ship-to2", right_on="ID", suffixes=('', '_customer'))
    .merge(plant, left_on="Plant", right_on="ID", suffixes=('_customer', '_plant'))
    .assign(del_date = lambda x: pd.to_datetime(x['Delivery_day'], format='%d.%m.%Y'))
)

data = (
    shpm
    .groupby('del_date', as_index=False)
    .agg(pal=('Pallets', 'sum'))
)

st.dataframe(data)


st.write("## Step 3/4: Model and Plot Data")
plot = (
    p9.ggplot(data) +
    p9.geom_line(p9.aes(x='del_date', y='pal'), color = "red") +
    p9.theme_bw() +
    p9.labs(x="Date", y="Pallets") +
    p9.ggtitle("Pallets per Day") +
    p9.theme(plot_title=p9.element_text(size=12, face=4, hjust=1))
)

st.pyplot(plot.draw())


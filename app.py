import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
import json
from copy import deepcopy

from time import sleep

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    return df


# st.write("Hello World and Class!")

# NOT LIKE THIS, THIS WILL RERUN EVERY TIME WE DO SOMETHING
# mpg_df_raw = pd.read_csv("data/mpg.csv")

mpg_df_raw = load_data("data/mpg.csv")
mpg_df = deepcopy(mpg_df_raw)

st.title("Introduction to streamlit")
st.header("MPG Data Exploration")


if st.checkbox("Show dataframe"):
    st.subheader("This is my dataset:")
    st.dataframe(mpg_df)

#left_col, right_col = st.columns(2)
left_col, mid_col, right_col = st.columns([3,1,1])
# first col: 60% / 3/5 


# left_col.write("Left column")
# mid_col.write("Middle column")
# with right_col:
#     st.write("Right column")

years = ["All"] + sorted(pd.unique(mpg_df["year"]))
year = left_col.selectbox("Choose a year", years)

show_means = mid_col.radio("Show class means", ["Yes", "No"])

plot_types = ["Matplotlib", "Plotly"]
plot_type = right_col.radio("Choose Plot type", plot_types)

if year == "All":
    reduced_df = mpg_df
else:
    reduced_df = mpg_df[mpg_df["year"] == year]

means = reduced_df.groupby("class").mean(numeric_only = True)

# matplotlib
m_fig, ax = plt.subplots(figsize = (10,8))
ax.scatter(reduced_df["displ"], reduced_df["hwy"], alpha = 0.7)
ax.set_title("Engine Size vs Highway Size Fuelage")
ax.set_xlabel("Displacement (Liters)")
ax.set_ylabel("MPG")

if show_means == "Yes":
    ax.scatter(means["displ"], means["hwy"], alpha = 0.7, color = "red", label = "Class Means")

# st.pyplot(m_fig)


# Plotly
p_fig = px.scatter(reduced_df, x= "displ", y = "hwy", opacity = 0.5,
                   range_x = [1,8], range_y = [10,50],
                   width = 750, height = 600,
                   labels = {"displ" : "Displacement (Liters)", "hwy": "MPG"},
                   title = "Engine Size vs Highway Size Fuelage"
                   )
p_fig.update_layout(title_font_size = 22)

if show_means == "Yes":
    p_fig.add_trace(go.Scatter(x=means["displ"], y = means["hwy"], mode = "markers", marker = {"color": "red"}))
    p_fig.update_layout(showlegend = False)


# st.plotly_chart(p_fig)

if plot_type == "Matplotlib":
    st.pyplot(m_fig)
else:
    st.plotly_chart(p_fig)

url = "https://archive.ics.uci.edu/ml/datasets/auto+mpg"
st.write("Data Source:", url)
# "This works too"

st.subheader("Streamlit map")
ds_geo = px.data.carshare()

ds_geo["lat"] = ds_geo["centroid_lat"]
ds_geo["lon"] = ds_geo["centroid_lon"]

st.dataframe(ds_geo.head())
st.map(ds_geo)
if "Counter" not in st.session_state:
    st.session_state["Counter"] = 0

def clicked():
    st.session_state["Counter"] += 1


st.button("Click", on_click = clicked)
st.write(st.session_state["Counter"])
import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="NSL-KDD Dashboard", layout="wide")

# Load Dataset
@st.cache_data
def load_data():
    df = pd.read_csv(
        "C:/Users/khany/OneDrive/Desktop/Grey Hat/NSL-KDD Exploratory Data Analysis(EDA) Dashboard/data/KDDTrain+.txt",
        header=None
    )
    df.columns = [
        "duration","protocol_type","service","flag","src_bytes","dst_bytes",
        "land","wrong_fragment","urgent","hot","num_failed_logins","logged_in",
        "num_compromised","root_shell","su_attempted","num_root","num_file_creations",
        "num_shells","num_access_files","num_outbound_cmds","is_host_login",
        "is_guest_login","count","srv_count","serror_rate","srv_serror_rate",
        "rerror_rate","srv_rerror_rate","same_srv_rate","diff_srv_rate",
        "srv_diff_host_rate","dst_host_count","dst_host_srv_count",
        "dst_host_same_srv_rate","dst_host_diff_srv_rate",
        "dst_host_same_src_port_rate","dst_host_srv_diff_host_rate",
        "dst_host_serror_rate","dst_host_srv_serror_rate",
        "dst_host_rerror_rate","dst_host_srv_rerror_rate","attack","level"
    ]
    return df

df = load_data()

# Sidebar Filters
st.sidebar.title("Filters")
attack_filter = st.sidebar.multiselect("Attack Type", df["attack"].unique())
protocol_filter = st.sidebar.multiselect("Protocol", df["protocol_type"].unique())
service_filter = st.sidebar.multiselect("Service", df["service"].unique())

filtered_df = df.copy()
if attack_filter:
    filtered_df = filtered_df[filtered_df["attack"].isin(attack_filter)]
if protocol_filter:
    filtered_df = filtered_df[filtered_df["protocol_type"].isin(protocol_filter)]
if service_filter:
    filtered_df = filtered_df[filtered_df["service"].isin(service_filter)]

st.title("🔍 NSL-KDD Network Intrusion Dashboard")

# Attack Distribution
st.subheader("Attack Distribution")
attack_fig = px.bar(
    filtered_df["attack"].value_counts(),
    title="Attack Types Distribution",
)
st.plotly_chart(attack_fig, use_container_width=True)

# Protocol Distribution
st.subheader("Protocol Type Distribution")
proto_fig = px.pie(
    filtered_df,
    names="protocol_type",
    title="Protocols Used",
)
st.plotly_chart(proto_fig, use_container_width=True)

# Service Distribution
st.subheader("Service Distribution")
service_fig = px.bar(
    filtered_df["service"].value_counts().head(15),
    title="Top 15 Services",
)
st.plotly_chart(service_fig, use_container_width=True)

# Traffic Pattern
st.subheader("Traffic Pattern: Source vs Destination Bytes")
traffic_fig = px.scatter(
    filtered_df.head(2000),
    x="src_bytes",
    y="dst_bytes",
    color="protocol_type",
    title="Traffic Behavior",
)
st.plotly_chart(traffic_fig, use_container_width=True)

# Correlation Matrix
st.subheader("Correlation Heatmap")
numeric_df = filtered_df.select_dtypes(include=["float64", "int64"]).corr()

fig, ax = plt.subplots(figsize=(15, 10))
sns.heatmap(numeric_df, cmap="coolwarm", ax=ax)
st.pyplot(fig)

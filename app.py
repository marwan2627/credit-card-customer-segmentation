
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Credit Card Customer Segmentation",
    page_icon="💳",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    customers = pd.read_csv("outputs/segmented_customers.csv")
    summary = pd.read_csv("outputs/cluster_summary.csv")
    pca = pd.read_csv("outputs/pca_results.csv")
    return customers, summary, pca

customers, summary, pca = load_data()

# Project title
st.title("💳 Credit Card Customer Segmentation")
st.markdown(
    "### Customer Segmentation Using Unsupervised Machine Learning"
)
st.write(
    "This dashboard explores customer behaviour and identifies "
    "five distinct customer segments using K-Means clustering."
)

st.divider()

# Key metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", f"{len(customers):,}")
col2.metric("Customer Segments", "5")
col3.metric("Primary Algorithm", "K-Means")

st.divider()

# Cluster distribution
st.subheader("Customer Segment Distribution")

cluster_counts = (
    customers["Cluster"]
    .value_counts()
    .sort_index()
    .reset_index()
)
cluster_counts.columns = ["Cluster", "Customers"]
cluster_counts["Segment"] = cluster_counts["Cluster"].map({
    0: "Low-Activity Customers",
    1: "Cash Advance Dependent",
    2: "Installment-Oriented",
    3: "High-Spending Active",
    4: "High-Balance Mixed-Usage"
})

fig = px.bar(
    cluster_counts,
    x="Segment",
    y="Customers",
    color="Segment",
    text="Customers",
    title="Number of Customers in Each Segment"
)
fig.update_layout(showlegend=False)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# PCA visualization
st.subheader("Customer Segments Visualization")
st.write(
    "The chart below represents customers in two dimensions "
    "using Principal Component Analysis (PCA)."
)

pca["Segment"] = pca["Cluster"].map({
    0: "Low-Activity Customers",
    1: "Cash Advance Dependent",
    2: "Installment-Oriented",
    3: "High-Spending Active",
    4: "High-Balance Mixed-Usage"
})

fig_pca = px.scatter(
    pca,
    x="PC1",
    y="PC2",
    color="Segment",
    title="PCA-Based Customer Segmentation",
    opacity=0.6
)
st.plotly_chart(fig_pca, use_container_width=True)

st.divider()

# Segment descriptions
st.subheader("Understanding Customer Segments")

segment_descriptions = {
    "Low-Activity Customers":
        "Customers with relatively low purchase activity.",
    "Cash Advance Dependent":
        "Customers who rely more on cash advances than purchases.",
    "Installment-Oriented":
        "Customers showing relatively frequent purchase activity.",
    "High-Spending Active":
        "Customers with high purchase amounts and frequent activity.",
    "High-Balance Mixed-Usage":
        "Customers with higher balances and a mix of purchases and cash advances."
}

for segment, description in segment_descriptions.items():
    with st.expander(segment):
        st.write(description)

st.divider()

st.caption(
    "Academic Major Project | Unsupervised Machine Learning | "
    "K-Means and Hierarchical Clustering"
)

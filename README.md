
# Credit Card Customer Segmentation Using Unsupervised Machine Learning

## Project Overview

This project focuses on segmenting credit card customers based on their spending behaviour and financial activity using unsupervised machine learning techniques.

The project uses the **CC GENERAL dataset** from Kaggle and applies K-Means clustering to identify groups of customers with similar characteristics.

A Streamlit dashboard is also developed to visualize and explore the identified customer segments.

## Objectives

- Analyze credit card customer behaviour.
- Perform data cleaning and preprocessing.
- Identify meaningful customer segments using clustering.
- Compare K-Means and Hierarchical Clustering.
- Visualize customer groups using PCA.
- Develop an interactive Streamlit dashboard.

## Dataset

**Dataset:** CC GENERAL

**Source:** Kaggle

The dataset contains 8,950 customer records and 18 columns describing credit card usage and customer financial behaviour.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Plotly
- Streamlit
- Jupyter Notebook

## Machine Learning Algorithms

### 1. K-Means Clustering

K-Means is the primary clustering algorithm used to divide customers into five clusters based on their financial behaviour.

### 2. Hierarchical Clustering

Agglomerative Hierarchical Clustering is implemented to compare its performance with K-Means.

### 3. Principal Component Analysis (PCA)

PCA reduces the feature dimensions to two components for visualizing customer segments.

## Methodology

1. Data loading and exploration.
2. Handling missing values using median imputation.
3. Outlier analysis using the IQR method.
4. Skewness analysis and log transformation.
5. Feature selection and standardization.
6. Determining the number of clusters using the Elbow Method and Silhouette Score.
7. Applying K-Means clustering.
8. Comparing K-Means with Hierarchical Clustering.
9. Evaluating clustering performance.
10. Visualizing customer segments using PCA.
11. Developing a Streamlit dashboard.

## Model Evaluation

The K-Means model with five clusters achieved the following results:

| Evaluation Metric | Result |
|---|---:|
| Silhouette Score | 0.2244 |
| Davies-Bouldin Index | 1.5879 |

Hierarchical Clustering with five clusters achieved:

| Evaluation Metric | Result |
|---|---:|
| Silhouette Score | 0.1586 |
| Davies-Bouldin Index | 1.9432 |

K-Means performed better than Hierarchical Clustering on both evaluation metrics.

The first two PCA components explain approximately **55.83%** of the total variance.

## Identified Customer Segments

Five customer segments were identified:

1. Low-Activity Customers
2. Cash Advance Dependent Customers
3. Installment-Oriented Customers
4. High-Spending Active Customers
5. High-Balance Mixed-Usage Customers

## Streamlit Dashboard

The project includes an interactive dashboard that displays:

- Total number of customers.
- Customer segment distribution.
- PCA-based customer visualization.
- Descriptions of the identified segments.

## Project Structure

```text
credit_card_customer_segmentation/
│
├── dataset/
│   └── CC GENERAL.csv
│
├── notebooks/
│   └── customer_segmentation.ipynb
│
├── models/
│   ├── kmeans_model.pkl
│   ├── scaler.pkl
│   └── pca_model.pkl
│
├── outputs/
│   ├── segmented_customers.csv
│   ├── cluster_summary.csv
│   └── pca_results.csv
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd credit_card_customer_segmentation
```

### 3. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Streamlit dashboard

```bash
python -m streamlit run app.py
```

## Conclusion

This project demonstrates how unsupervised machine learning can be used to identify customer groups based on credit card usage patterns.

K-Means clustering provided a practical segmentation of customers into five groups, while Hierarchical Clustering was used for comparison. The Streamlit dashboard makes the results easier to explore and understand.

---

**Academic Major Project | Unsupervised Machine Learning**

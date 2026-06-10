# Customer Segmentation Analysis using Python & Power BI

## Project Overview

This project focuses on segmenting customers based on their annual income and spending behavior using **K-Means Clustering**. The segmented customer data is further visualized through an interactive **Power BI dashboard** to generate actionable business insights and support data-driven decision-making.

The objective of this project is to identify distinct customer groups, understand purchasing patterns, and help businesses develop targeted marketing strategies.

---

## Dashboard Preview

<img width="2075" height="1200" alt="Customer Segmentation Dashboard" src="https://github.com/user-attachments/assets/4070c0b3-da31-461e-83b6-bc11597cc3bf" />


---

## Objectives

- Segment customers based on their spending behavior and income levels.
- Identify meaningful customer groups using machine learning.
- Analyze the characteristics of each customer segment.
- Build an interactive Power BI dashboard for business users.
- Generate insights to support customer-focused decision-making.

---

## Technologies Used

### Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

### Power BI
- Interactive Dashboard Design
- KPI Cards
- Slicers and Filters
- Data Visualization
- Business Insights

---

## Project Workflow

### 1. Data Preparation
- Loaded customer dataset.
- Checked for missing values.
- Removed incomplete records.

### 2. Feature Selection
The following features were selected for clustering:

- Annual Income (k$)
- Spending Score (1–100)

### 3. Data Scaling
Used **StandardScaler** to normalize the data before clustering.

### 4. Optimal Cluster Selection
Applied the **Elbow Method** to determine the optimal number of clusters.

### 5. Customer Segmentation
Implemented **K-Means Clustering** with 5 clusters.

### 6. Business Interpretation
Assigned meaningful names to each customer segment.

### 7. Dashboard Development
Developed an interactive Power BI dashboard to visualize customer behavior and segment characteristics.

---

## Customer Segments Identified

| Segment Name | Description |
|-------------|-------------|
| High-Spending Budget | Lower-income customers with high spending behavior |
| Average Customers | Customers with moderate income and spending |
| Regular Customers | Stable customers with balanced spending patterns |
| Conservative High-Income | Higher-income customers with cautious spending habits |
| Luxury Income Low Engagement | Very high-income customers with low spending activity |

---

## Key Insights

- High-Spending Budget customers exhibit the highest spending scores despite lower income levels.
- Luxury Income Low Engagement customers represent potential upselling opportunities.
- Regular Customers form the core customer base.
- Customer behavior varies significantly across different segments.
- Customer segmentation can support personalized marketing strategies and improve business outcomes.

---

## Power BI Dashboard Features

- KPI Cards
  - Total Customers
  - Average Spending Score
  - Average Annual Income
  - Total Segments

- Customer Segment Distribution (Donut Chart)

- Customer Segmentation Scatter Plot

- Segment Summary Table

- Average Spending Score by Segment

- Interactive Filters
  - Age
  - Gender
  - Segment Name

---

## Future Enhancements

- Implement Customer Churn Prediction models.
- Experiment with alternative clustering techniques.
- Deploy the dashboard to Power BI Service.
- Develop a web-based analytics application.

---

## Author

**Arul Prakash M**

LinkedIn: https://linkedin.com/in/arul-prakash-m

GitHub: https://github.com/Arul-Prakash-m

---

If you found this project interesting, feel free to ⭐ the repository.

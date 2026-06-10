import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("data/Mall_Customers.csv")
df = df.dropna()

X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=5, random_state=42)

df['Cluster'] = kmeans.fit_predict(X_scaled)

segment_names = {
    0: "Conservative High-Income",
    1: "High-Spending Budget",
    2: "Regular Customers",
    3: "Luxury Income Low Engagement",
    4: "Average Customers"
}

df['Segment Name'] = df['Cluster'].map(segment_names)

df.to_csv("customer_segments.csv", index=False)

print("customer_segments.csv created successfully")
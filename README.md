# 🛫 TechFlight Data Lakehouse – Beginner Developer Guide

Welcome to the **TechFlight Data Lakehouse Project**!  
This guide is written for **freshers (beginners)** who are new to Databricks, Spark, and Data Engineering.  
Follow this document step by step, and you will be able to run the project successfully.

---

## 🌐 What is This Project?
TechFlight (an airline) has lots of raw data stored in **CSV files** (like flights, bookings, passengers).  
The goal of this project is to **organize, clean, and analyze** this data using the **Medallion Architecture**:

1. **Bronze Layer** → Load raw CSV files into Spark DataFrames (as-is).  
2. **Silver Layer** → Clean the data (remove errors, fix types, handle nulls).  
3. **Analytics Layer** → Run SQL queries to answer 10 real business questions.

---

## 📂 Project Structure
When you unzip the project, you will see:

```
techflight_datalakehouse/
│── README.md                  <- This guide
│── notebooks/
│   ├── bronze_layer.py        <- Step 1: Load raw CSVs
│   ├── silver_layer.py        <- Step 2: Clean and transform data
│   └── analytics_queries.py   <- Step 3: Run analytics queries
│── data/
│   ├── flights.csv
│   ├── bookings.csv
│   ├── passengers.csv
│   ├── carriers.csv
│   └── airports.csv
```

---

## 🖥️ Tools You Need

### Option A – Use Databricks (Recommended ✅)
- Free cloud-based platform for Spark.  
- Sign up here: https://community.cloud.databricks.com  

### Option B – Run Locally
- Install **Python 3.x**
- Install **PySpark** by running:
  ```bash
  pip install pyspark
  ```

---

## 🚀 How to Run (Step by Step)

### Step 1: Upload Data to Databricks
1. Log in to **Databricks Community Edition**.  
2. On the left sidebar, click **Data → DBFS → Upload File**.  
3. Upload all CSVs from the `data/` folder to this path:  
   ```
   /FileStore/techflight/
   ```

So you will have:
- `/FileStore/techflight/flights.csv`
- `/FileStore/techflight/bookings.csv`
- `/FileStore/techflight/passengers.csv`
- `/FileStore/techflight/carriers.csv`
- `/FileStore/techflight/airports.csv`

---

### Step 2: Create a Cluster
1. Go to **Compute → Create Cluster**.  
2. Choose:
   - Runtime: **Databricks Runtime 11.x (includes Apache Spark 3.x & Scala 2.12)**  
   - Node type: Smallest free option (e.g., `Standard_DS3_v2`).  
3. Start the cluster.  

---

### Step 3: Import the Notebooks
1. Go to **Workspace → Import**.  
2. Upload the 3 notebooks from the `notebooks/` folder:  
   - `bronze_layer.py`  
   - `silver_layer.py`  
   - `analytics_queries.py`  

---

### Step 4: Run the Bronze Layer Notebook
- Open `bronze_layer.py`.  
- Click **Run All**.  
- This will:
  - Load all CSVs into Spark DataFrames.  
  - Register **temporary views** (bronze_flights, bronze_bookings, bronze_passengers, etc.).  

✅ Check by running:
```sql
SELECT * FROM bronze_flights LIMIT 5;
```

---

### Step 5: Run the Silver Layer Notebook
- Open `silver_layer.py`.  
- Click **Run All**.  
- This will:
  - Convert column types (e.g., strings → dates, numbers).  
  - Remove invalid data (negative age, negative distance, etc.).  
  - Standardize categories (gender → Male/Female/Unknown).  
  - Join flights with carriers to add carrier names.  
- Creates **silver_flights, silver_passengers, silver_bookings**.  

✅ Check by running:
```sql
SELECT * FROM silver_flights LIMIT 5;
```

---

### Step 6: Run the Analytics Notebook
- Open `analytics_queries.py`.  
- Run each query step by step.  
- You will answer **10 business questions**, like:  
  1. Top 5 busiest airports  
  2. Average delay by carrier & month  
  3. On-time performance per carrier  
  4. Monthly revenue trends  
  5. Passenger demographics  
  6. Most popular fare class  
  7. Carrier with most diverse routes  
  8. Passengers with high baggage count  
  9. Online vs offline booking channel preference  
  10. Route profitability index  

---

## 🧑‍💻 Tips for Freshers
- Always run **bronze_layer.py first**, then **silver_layer.py**, then **analytics_queries.py**.  
- Use `.printSchema()` on a DataFrame to see column types.  
- Use `.show()` to quickly check data.  
- Don’t panic if you see warnings — focus on errors.  
- If something doesn’t load, check your **file path** in `/FileStore/techflight/`.  

---

## ✅ Deliverables You Will Have
After running everything, you will get:
- **Bronze Views** → Raw CSV data in Spark.  
- **Silver Views** → Clean and enriched data.  
- **Analytics Results** → Business insights in table format.  

Congratulations 🎉 You just built your first **Data Lakehouse pipeline**!  

---

## 🔮 Next Steps (Optional)
- Add a **Gold Layer** (aggregated business metrics).  
- Save data as **Delta tables** instead of just views.  
- Schedule jobs with **Databricks Workflows**.  
- Connect BI tools (Tableau, PowerBI).  

<div align="center">

# 🛒 E-COMMERCE SALES & PROFITABILITY ANALYTICS

### End-to-End Data Analytics | Python | EDA | Power BI | Business Intelligence

<p>
  <img src="https://img.shields.io/badge/Project-E--Commerce%20Analytics-0A66C2?style=for-the-badge&logo=googleanalytics&logoColor=white">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black">
  <img src="https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge">
</p>

<p>
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=flat-square&logo=pandas">
  <img src="https://img.shields.io/badge/NumPy-Statistical%20Analysis-013243?style=flat-square&logo=numpy">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=flat-square">
  <img src="https://img.shields.io/badge/Seaborn-EDA-4C72B0?style=flat-square">
  <img src="https://img.shields.io/badge/GitHub-Version%20Control-181717?style=flat-square&logo=github">
</p>

<br>

**Transforming Raw E-Commerce Transactions into Actionable Business Insights**

<p>
  A complete data analytics project covering data cleaning, statistical analysis,
  exploratory data analysis, visualization, and interactive Power BI reporting.
</p>

</div>

---

# 📌 Table of Contents

- [📖 Project Overview](#-project-overview)
- [🎯 Problem Statement](#-problem-statement)
- [🎯 Project Objectives](#-project-objectives)
- [📂 Dataset Description](#-dataset-description)
- [🛠️ Tools & Technologies](#️-tools--technologies)
- [🏗️ Project Structure](#️-project-structure)
- [🧹 Data Cleaning & Preprocessing](#-data-cleaning--preprocessing)
- [📊 Exploratory Data Analysis](#-exploratory-data-analysis-eda)
- [📈 Data Visualizations](#-data-visualizations)
- [📊 Power BI Dashboard](#-power-bi-dashboard)
- [💡 Key Business Insights](#-key-business-insights)
- [🚀 Business Recommendations](#-business-recommendations)
- [⚙️ How to Run the Project](#️-how-to-run-the-project)
- [📚 Skills Demonstrated](#-skills-demonstrated)
- [🏁 Conclusion](#-conclusion)
- [👨‍💻 Author](#-author)

---

# 📖 Project Overview

This project focuses on analyzing e-commerce retail transactions to understand sales performance, profitability, customer purchasing behavior, regional performance, and payment preferences.

The project follows a complete **End-to-End Data Analytics Workflow**, starting with raw transaction data and progressing through data cleaning, feature engineering, statistical analysis, exploratory data analysis, visualization, and interactive business intelligence reporting.

Python libraries are used to clean, process, analyze, and visualize the dataset, while Microsoft Power BI is used to develop an interactive executive dashboard.

The final objective is to convert raw transactional data into meaningful insights that support better business decisions and improve overall profitability.

### 📌 Project Highlights

<table>
<tr>
<td width="50%">

<h3 align="center">🗂️ Data Processing</h3>
<p align="center">
Raw Dataset → Data Cleaning → Feature Engineering
</p>

</td>
<td width="50%">

<h3 align="center">📊 Data Analytics</h3>
<p align="center">
Statistics → EDA → Correlation Analysis
</p>

</td>
</tr>
<tr>
<td width="50%">

<h3 align="center">📈 Visualization</h3>
<p align="center">
Matplotlib → Seaborn → Analytical Charts
</p>

</td>
<td width="50%">

<h3 align="center">💼 Business Intelligence</h3>
<p align="center">
Power BI → Interactive Dashboard → Insights
</p>

</td>
</tr>
</table>

---

# 🎯 Problem Statement

E-commerce businesses frequently generate high sales volumes across different product categories and regions. However, higher revenue does not always translate into higher profitability.

Factors such as product pricing, discount percentages, product costs, regional demand, and customer purchasing preferences can significantly influence overall business performance.

The objective of this project is to:

- Identify the highest-revenue product categories.
- Compare revenue generation with actual profitability.
- Analyze regional sales performance.
- Understand customer payment preferences.
- Identify seasonal sales trends.
- Evaluate the relationship between revenue and profit.
- Develop actionable recommendations to improve business profitability.

---

# 🎯 Project Objectives

The major objectives of this project are:

1. **Data Cleaning:** Identify and remove duplicate transactions and handle missing values.
2. **Data Transformation:** Convert data types and create meaningful analytical features.
3. **Statistical Analysis:** Calculate descriptive statistics and evaluate numerical distributions.
4. **Exploratory Data Analysis:** Analyze sales, profit, product categories, and regional performance.
5. **Correlation Analysis:** Understand relationships between important business variables.
6. **Data Visualization:** Create meaningful charts and graphical representations.
7. **Power BI Reporting:** Develop an interactive dashboard with KPIs, slicers, and dynamic visualizations.
8. **Business Recommendations:** Translate analytical findings into practical business strategies.

---

# 📂 Dataset Description

The project uses an e-commerce retail transaction dataset containing intentionally introduced duplicate records and missing values for practical data-cleaning exercises.

### 📁 Dataset Summary

| Dataset | Records | Columns | Description |
|:---|---:|---:|:---|
| Raw Dataset | 520 | 9 | Original transactional dataset |
| Cleaned Dataset | 500 | 14 | Processed and enriched dataset |

**Analysis Period:** January 2025 – November 2025

### 📋 Dataset Features

| Column Name | Description |
|:---|:---|
| `Order_ID` | Unique transaction identifier |
| `Order_Date` | Date of purchase |
| `Region` | Geographical sales region |
| `Category` | Product category |
| `Quantity` | Number of units purchased |
| `Unit_Price` | Selling price per unit |
| `Discount_Pct` | Applied discount percentage |
| `Customer_Rating` | Customer satisfaction rating |
| `Payment_Mode` | Customer payment method |
| `Gross_Sales` | Total sales before discount |
| `Discount_Amount` | Total discount applied |
| `Net_Revenue` | Revenue after discount |
| `Profit` | Profit generated from transactions |
| `Month` | Extracted month from order date |

### 📌 Dataset Transformation

<details>
<summary><b>🔍 View Dataset Processing Summary</b></summary>

<br>

**Before Cleaning:**
- 520 transaction records.
- 9 original columns.
- Duplicate order records.
- Missing values in selected columns.

**After Cleaning:**
- 500 unique transactions.
- 14 analytical columns.
- Missing values handled.
- Duplicate records removed.
- Additional business metrics generated.

</details>

---

# 🛠️ Tools & Technologies

The following tools and technologies were used throughout the project.

| Technology | Purpose |
|:---|:---|
| 🐍 Python | Data processing and analytical programming |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations and statistical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization and heatmaps |
| Microsoft Power BI | Interactive dashboard development |
| Git | Version control |
| GitHub | Project hosting and documentation |
| Jupyter Notebook / Python Scripts | Data analysis and execution |

---

# 🏗️ Project Structure

The project is organized into separate directories for datasets, Python scripts, charts, and Power BI dashboard files.

<pre>
E-Commerce-Sales-Profitability-Analytics/
│
├── data/
│   ├── raw_ecommerce_sales.csv
│   └── cleaned_ecommerce_sales.csv
│
├── charts/
│   ├── 01_category_revenue_profit.png
│   ├── 02_monthly_revenue_trend.png
│   ├── 03_region_sales_share.png
│   ├── 04_payment_mode_distribution.png
│   ├── 05_correlation_heatmap.png
│   └── powerbi_dashboard.png
│
├── dashboard_and_ppt/
│   └── Ecommerce_Sales_Dashboard.pbix
│
├── 01_create_and_clean_data.py
├── 02_eda_analysis.py
├── 03_data_visualization.py
│
└── README.md
</pre>

---

# 🧹 Data Cleaning & Preprocessing

**Python Script:** `01_create_and_clean_data.py`

Data cleaning is an essential stage of the analytics lifecycle. The raw dataset was processed to improve data quality, consistency, and reliability.

### 1️⃣ Duplicate Removal

- Identified duplicate transaction records using `Order_ID`.
- Removed 20 duplicate records.
- Reduced the dataset from 520 to 500 unique transactions.

### 2️⃣ Missing Value Handling

Missing values were handled using appropriate statistical techniques.

| Column | Missing Value Treatment |
|:---|:---|
| `Region` | Mode Imputation |
| `Quantity` | Median Imputation |
| `Customer_Rating` | Mean Imputation |

### 3️⃣ Feature Engineering

Converted `Order_Date` into datetime format and generated additional analytical columns.

**Calculated Features:**

- `Gross_Sales`
- `Discount_Amount`
- `Net_Revenue`
- `Profit`
- `Month`

### 4️⃣ Data Quality Improvements

- Removed duplicate transactions.
- Handled missing values.
- Converted date columns into appropriate datetime format.
- Created additional calculated metrics.
- Prepared a structured dataset for further analysis.

---

# 📊 Exploratory Data Analysis (EDA)

**Python Script:** `02_eda_analysis.py`

Exploratory Data Analysis was performed to identify patterns, trends, relationships, and potential outliers in the cleaned e-commerce dataset.

### 1️⃣ Descriptive Statistical Analysis

Calculated important statistical measures for numerical variables.

| Statistical Measure | Purpose |
|:---|:---|
| Mean | Identifies average values |
| Median | Determines the middle value |
| Standard Deviation | Measures data dispersion |
| Quartiles | Understands data distribution |
| Minimum & Maximum | Identifies value ranges |

The analysis covered:

- Net Revenue
- Profit
- Discount Percentage
- Customer Ratings
- Unit Price
- Quantity

### 2️⃣ Category & Regional Analysis

Aggregated business metrics across:

- 5 product categories.
- 4 geographical regions.

Analyzed the following metrics:

- Total Orders
- Total Units Sold
- Net Revenue
- Total Profit

### 3️⃣ Correlation Analysis

Correlation analysis was performed to understand the relationships between numerical business variables.

**Key Findings:**

| Variable Relationship | Correlation |
|:---|---:|
| Net Revenue & Profit | 0.93 |
| Unit Price & Net Revenue | 0.85 |

**Interpretation:**

- Net Revenue and Profit demonstrate a strong positive correlation.
- Unit Price and Net Revenue also show a strong positive relationship.
- Higher transaction revenue generally contributes to higher absolute profit in this dataset.

### 4️⃣ Outlier Detection Using IQR

The Interquartile Range (IQR) method was applied to identify unusually high-value transactions.

**Analysis Result:**

| Metric | Result |
|:---|---:|
| Analyzed Feature | Net Revenue |
| Upper Outlier Threshold | ₹44,155.21 |
| High-Value Outliers Identified | 46 |

A total of 46 high-value transactions were identified.

These transactions may represent bulk purchases or premium product orders and can provide useful insights into high-value customer purchasing behavior.

---

# 📈 Data Visualizations

**Python Script:** `03_data_visualization.py`

Matplotlib and Seaborn were used to create analytical charts for understanding sales performance, profitability, customer behavior, and regional contribution.

### 📊 Visualization Gallery

<table>
<tr>
<td width="50%" align="center">

<h3>1. Category Revenue & Profit</h3>

<img src="charts/01_category_revenue_profit.png" width="100%" alt="Category Revenue and Profit Comparison">

<p><i>Compares net revenue and profit across product categories.</i></p>

</td>
<td width="50%" align="center">

<h3>2. Monthly Revenue Trend</h3>

<img src="charts/02_monthly_revenue_trend.png" width="100%" alt="Monthly Revenue Trend">

<p><i>Tracks revenue fluctuations from January to November 2025.</i></p>

</td>
</tr>
<tr>
<td width="50%" align="center">

<h3>3. Regional Sales Share</h3>

<img src="charts/03_region_sales_share.png" width="100%" alt="Regional Revenue Share">

<p><i>Displays the revenue contribution of four regions.</i></p>

</td>
<td width="50%" align="center">

<h3>4. Payment Mode Distribution</h3>

<img src="charts/04_payment_mode_distribution.png" width="100%" alt="Payment Mode Distribution">

<p><i>Compares transaction volumes across payment methods.</i></p>

</td>
</tr>
</table>

### 5️⃣ Correlation Heatmap

<div align="center">

<img src="charts/05_correlation_heatmap.png" width="85%" alt="Correlation Heatmap">

<p><i>Visual representation of relationships between numerical business metrics.</i></p>

</div>

---

# 📊 Power BI Dashboard

The project includes an interactive executive dashboard developed using **Microsoft Power BI Desktop**.

**Dashboard File:** `dashboard_and_ppt/Ecommerce_Sales_Dashboard.pbix`

The dashboard consolidates important business performance indicators into a single reporting interface.

### 📌 Key Performance Indicators (KPIs)

<table>
<tr>
<td align="center" width="33%">

<h2>₹7.06M</h2>

<b>Total Net Revenue</b>

</td>
<td align="center" width="33%">

<h2>₹2.17M</h2>

<b>Total Profit</b>

</td>
<td align="center" width="33%">

<h2>500</h2>

<b>Total Orders</b>

</td>
</tr>
</table>

### 📈 Dashboard Components

| Dashboard Visual | Business Purpose |
|:---|:---|
| KPI Cards | Display overall revenue, profit, and order count |
| Clustered Column Chart | Compare revenue and profit by category |
| Line Chart | Analyze monthly revenue trends |
| Donut Chart | Display regional revenue contribution |
| Clustered Bar Chart | Compare orders by payment method |
| Region Slicer | Filter dashboard by geographical region |
| Category Slicer | Filter dashboard by product category |

### 🖥️ Dashboard Preview

<div align="center">

<img src="charts/powerbi_dashboard.png" width="100%" alt="E-Commerce Sales Power BI Dashboard">

**E-Commerce Sales & Profitability Dashboard – 2025**

</div>

---

# 💡 Key Business Insights

The analysis of 500 unique transactions revealed several important business findings.

### 1️⃣ Overall Revenue & Profitability

- Total Net Revenue: **₹7.06 Million**
- Total Profit: **₹2.17 Million**
- Total Orders: **500**
- Overall Profit Margin: **Approximately 30.7%**

The business demonstrates a healthy overall profit contribution relative to its net revenue.

### 2️⃣ Category Revenue vs. Profitability

- **Electronics** generates the highest net revenue due to higher unit prices.
- **Books and Beauty** deliver stronger profit margins per unit sold.
- Revenue leadership and profit-margin leadership differ across categories.

This highlights the importance of evaluating profitability alongside total revenue.

### 3️⃣ Regional Performance

The East region leads overall revenue generation.

| Region | Net Revenue | Revenue Share |
|:---|---:|---:|
| East | ₹2.21M | 31.32% |
| North | ₹1.84M | 26.07% |
| West | ₹1.62M | 22.92% |
| South | ₹1.39M | 19.68% |

**Key Observation:** East is the strongest revenue-generating region, whereas South represents an opportunity for targeted business expansion.

### 4️⃣ Seasonal Revenue Trends

Monthly revenue analysis identified noticeable fluctuations during 2025.

- July 2025 recorded a significant revenue spike.
- September 2025 also showed strong revenue performance.
- August 2025 experienced a temporary revenue decline.

These patterns suggest opportunities for seasonal promotions and improved sales planning.

### 5️⃣ Customer Payment Preferences

- Debit Card and UPI account for the highest order volumes.
- Digital payment methods demonstrate strong customer adoption.
- Cash on Delivery has comparatively lower preference.

This indicates that customers increasingly prefer convenient digital payment options.

---

# 🚀 Business Recommendations

Based on the analytical findings, the following business strategies are recommended.

### 1️⃣ Increase Profitability Through Product Bundling

Electronics generates the highest revenue, while Books and Beauty demonstrate stronger profit margins.

**Recommended Actions:**

- Introduce bundled offers combining Electronics with high-margin products.
- Promote complementary product combinations.
- Use targeted discounts instead of applying uniform discounts across all categories.
- Encourage customers to purchase multiple products in a single transaction.

**Expected Benefit:** Higher average order value and improved overall profitability.

### 2️⃣ Improve Regional Sales Performance

The South region currently contributes the lowest revenue share at approximately 19.68%.

**Recommended Actions:**

- Launch region-specific promotional campaigns.
- Offer targeted discounts based on regional customer demand.
- Improve delivery incentives and customer engagement.
- Analyze product preferences within the South region.

**Expected Benefit:** Increased regional revenue contribution and improved market penetration.

### 3️⃣ Optimize Seasonal Marketing Campaigns

July and September showed strong revenue performance, while August experienced a temporary decline.

**Recommended Actions:**

- Replicate successful promotional strategies during weaker months.
- Launch targeted campaigns before expected seasonal peaks.
- Monitor monthly sales performance.
- Optimize advertising budgets based on historical demand patterns.

**Expected Benefit:** More consistent monthly revenue generation.

### 4️⃣ Strengthen Digital Payment Adoption

UPI and Debit Card transactions represent the highest order volumes.

**Recommended Actions:**

- Introduce UPI-based promotional incentives.
- Provide exclusive offers for digital payments.
- Improve the digital checkout experience.
- Monitor payment-mode performance regularly.

**Expected Benefit:** Improved customer convenience and a smoother checkout experience.

---

# ⚙️ How to Run the Project

Follow these steps to execute the Python analysis locally.

### Step 1: Clone the Repository

<pre>
git clone YOUR_GITHUB_REPOSITORY_URL
</pre>

### Step 2: Navigate to the Project Directory

<pre>
cd E-Commerce-Sales-Profitability-Analytics
</pre>

### Step 3: Install Required Libraries

<pre>
pip install pandas numpy matplotlib seaborn
</pre>

### Step 4: Execute Data Cleaning

<pre>
python 01_create_and_clean_data.py
</pre>

### Step 5: Execute Exploratory Data Analysis

<pre>
python 02_eda_analysis.py
</pre>

### Step 6: Generate Visualizations

<pre>
python 03_data_visualization.py
</pre>

### Step 7: Open the Power BI Dashboard

1. Open Microsoft Power BI Desktop.
2. Navigate to the `dashboard_and_ppt` directory.
3. Open `Ecommerce_Sales_Dashboard.pbix`.
4. Refresh the dataset if required.
5. Explore the interactive dashboard using Region and Category slicers.

---

# 📚 Skills Demonstrated

Through this project, the following technical and analytical skills were developed:

<table>
<tr>
<td width="50%" valign="top">

### 🐍 Python & Data Analytics

- Python Programming
- Pandas Data Manipulation
- NumPy Operations
- Data Cleaning
- Missing Value Imputation
- Duplicate Removal
- Feature Engineering

</td>
<td width="50%" valign="top">

### 📊 Statistics & EDA

- Descriptive Statistics
- Mean, Median & Quartiles
- Standard Deviation
- Correlation Analysis
- IQR Outlier Detection
- Regional Analysis
- Category Analysis

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📈 Data Visualization

- Matplotlib
- Seaborn
- Bar Charts
- Line Charts
- Distribution Charts
- Correlation Heatmaps
- Business Data Storytelling

</td>
<td width="50%" valign="top">

### 💼 Business Intelligence

- Microsoft Power BI
- KPI Development
- Interactive Dashboards
- Business Performance Analysis
- Revenue & Profitability Analysis
- Business Recommendations
- Data-Driven Decision Making

</td>
</tr>
</table>

---

# 🏁 Conclusion

The E-Commerce Sales & Profitability Analytics Project demonstrates a complete end-to-end data analytics workflow, transforming raw transactional data into meaningful business intelligence.

Using Python, Pandas, NumPy, Matplotlib, and Seaborn, the project successfully performs data cleaning, feature engineering, statistical analysis, exploratory data analysis, and visualization.

The Power BI dashboard provides an interactive overview of key performance indicators, category-level profitability, regional revenue contribution, monthly sales trends, and customer payment preferences.

The analysis identifies Electronics as the leading revenue category, East as the strongest regional market, and Books and Beauty as categories with stronger profit margins.

Overall, this project demonstrates how data analytics and business intelligence can support informed decision-making, improve profitability, and identify new opportunities for business growth.

---

# 👨‍💻 Author

<div align="center">

<img src="https://img.shields.io/badge/Author-Nishant%20Tyagi-blue?style=for-the-badge">

### Nishant Tyagi

**B.Tech – Computer Science & Engineering**

📍 SCET Ghaziabad

🎓 Data Analytics Intern – InternNova

<br>

<a href="https://github.com/nishanttyagi8630">
  <img src="https://img.shields.io/badge/GitHub-nishanttyagi8630-181717?style=for-the-badge&logo=github">
</a>

<br><br>

**Thank You for Visiting This Repository!**

⭐ If you find this project useful, consider giving it a star.

</div>

---

<div align="center">

### 📊 Turning Data into Insights. Turning Insights into Decisions.

**E-Commerce Sales & Profitability Analytics | 2025**

</div>
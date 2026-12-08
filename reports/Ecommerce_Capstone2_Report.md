# E-Commerce Customer Behaviour and Sales Analysis

## 1. Project Overview

This project focuses on analyzing e-commerce customer behaviour and sales performance using Python and MySQL. The main objective is to identify sales trends, understand customer purchasing patterns, evaluate product category performance, and generate useful business insights.

Python was used for data inspection, cleaning, preparation, and visualization. MySQL was used to store the cleaned dataset and perform SQL-based business analysis. Pandas, Matplotlib, and Seaborn were used to retrieve, analyze, and visualize the results.

## 2. Problem Statement and Objectives

### Problem Statement

E-commerce businesses generate large amounts of customer and transaction data. Analyzing this data helps businesses understand customer preferences, sales performance, and operational efficiency. This project uses customer behaviour and sales data to identify useful patterns and support data-driven business decisions.

### Project Objectives

1. Analyze overall sales revenue and order patterns.
2. Identify high-performing and low-performing product categories.
3. Compare sales performance across different cities.
4. Understand customer purchasing behaviour.
5. Analyze payment methods and device preferences.
6. Evaluate customer ratings across product categories.
7. Compare average delivery times across cities.
8. Present findings through SQL queries and Python visualizations.

## 3. Dataset Description

The dataset used in this project is **E-Commerce Customer Behaviour & Sales Analysis – TR**, obtained from Kaggle.

The dataset contains 5,000 records and 18 columns. It includes customer details, order information, product categories, payment methods, device types, delivery information, and customer ratings.

### Dataset Details

| Attribute | Description |
|---|---|
| Total Records | 5,000 |
| Total Columns | 18 |
| Date Range | 1 January 2023 – 26 March 2024 |
| Data Type | Numeric, categorical, and date |
| Primary Key | Order_ID |

### Important Dataset Columns

- **Order_ID:** Unique order identifier
- **Customer_ID:** Customer identifier
- **Date:** Order date
- **Age, Gender, City:** Customer information
- **Product_Category:** Purchased product category
- **Unit_Price, Quantity, Discount_Amount, Total_Amount:** Sales information
- **Payment_Method:** Payment method used
- **Device_Type:** Device used for the order
- **Session_Duration_Minutes, Pages_Viewed:** Customer browsing behaviour
- **Is_Returning_Customer:** Indicates whether the customer is returning
- **Delivery_Time_Days:** Delivery duration
- **Customer_Rating:** Customer rating
**Dataset Source:** https://www.kaggle.com/datasets/umuttuygurr/e-commerce-customer-behavior-and-sales-analysis-tr

## 4. Tools and Technologies

The following tools and technologies were used to complete this project:

| Tool | Purpose |
|---|---|
| Python | Data cleaning, preparation, and analysis |
| Pandas | Data loading, manipulation, and SQL result handling |
| NumPy | Numerical data handling |
| MySQL | Data storage and SQL-based analysis |
| MySQL Connector | Connecting Python with MySQL |
| Matplotlib | Creating data visualizations |
| Seaborn | Creating statistical charts |
| Jupyter Notebook | Executing and documenting Python code |
| MySQL Workbench | Creating the database and running SQL queries |
| PyCharm | Project development environment |

### Technologies Workflow

Python was used to clean and prepare the dataset. The cleaned data was then loaded into a MySQL database. SQL queries were executed to answer business questions, and the results were retrieved into Pandas to create visualizations using Matplotlib and Seaborn.

## 5. Data Cleaning and Preparation

The dataset was loaded into Python using Pandas and inspected to understand its structure, data types, and quality.

The following data quality checks and preparation steps were performed:

1. Checked the dataset dimensions and column names.
2. Checked for missing values. No missing values were found.
3. Checked for duplicate rows. No duplicate rows were found.
4. Checked the Order_ID column for duplicate identifiers. All 5,000 Order_ID values were unique.
5. Converted the Date column from string format into a datetime data type.
6. Checked for invalid date values. No invalid dates were found.
7. Checked numeric columns for negative values. No negative values were found.
8. Saved the prepared dataset as `ecommerce_cleaned.csv`.

### Cleaning Summary

| Data Quality Check | Result |
|---|---:|
| Total Rows | 5,000 |
| Total Columns | 18 |
| Missing Values | 0 |
| Duplicate Rows | 0 |
| Duplicate Order IDs | 0 |
| Invalid Dates | 0 |
| Negative Numeric Values | 0 |

The cleaned dataset was saved and later loaded into the MySQL database for further analysis.

## 6. MySQL Database and SQL Analysis

A MySQL database named `ecommerce_capstone2` was created to store the cleaned e-commerce dataset. A table named `ecommerce_customers` was created with 18 columns corresponding to the dataset fields.

The cleaned dataset containing 5,000 records was loaded into the table using Python and MySQL Connector. The successful data load was verified using SQL queries such as `SELECT COUNT(*)` and `SELECT * LIMIT 5`.

### Business Questions and SQL Analysis

Ten business questions were answered using SQL:

1. What is the total sales revenue?
2. Which product category generates the highest revenue?
3. Which city generates the highest revenue?
4. Which payment method is used most frequently?
5. How many orders are from returning and new customers?
6. Which product category has the highest average customer rating?
7. Which product category has the highest number of orders?
8. Which city has the shortest average delivery time?
9. Which device type is used for the most orders?
10. How is revenue distributed across customer genders?

SQL aggregation functions such as `SUM()`, `COUNT()`, and `AVG()` were used along with `GROUP BY`, `ORDER BY`, and `ROUND()` to analyze the data.

The SQL queries are documented in the project file `ecommerce_analysis.sql`.

### SQL Analysis Results Summary

The SQL queries provided measurable results about the business:

| Metric | Result |
|---|---:|
| Total Sales Revenue | 4,915,544.57 |
| Total Orders | 5,000 |
| Returning Customer Orders | 2,990 |
| New Customer Orders | 2,010 |
| Most Used Payment Method | Credit Card |
| Most Used Device | Mobile |
| Highest Revenue Category | Electronics |
| Highest Revenue City | Istanbul |

These results provide an overview of sales performance and customer activity. They also help identify areas that may need further investigation, such as delivery performance and lower-revenue product categories.

## 7. Key Findings

The SQL analysis produced the following key findings from the 5,000 e-commerce orders:

1. **Total Sales Revenue:** The overall sales revenue was 4,915,544.57.
2. **Product Category Performance:** Electronics generated the highest revenue (2,328,806.81), while Books generated the lowest revenue (72,744.52).
3. **City Performance:** Istanbul recorded the highest revenue (1,334,122.56), while Eskisehir recorded the lowest (178,978.43).
4. **Payment Preferences:** Credit Card was the most frequently used payment method, accounting for 2,012 orders. Cash on Delivery was the least used, with 248 orders.
5. **Customer Type:** Returning customers placed 2,990 orders, compared with 2,010 orders from new customers.
6. **Customer Ratings:** Books had the highest average rating (3.97), while Food had the lowest (3.83).
7. **Order Categories:** Sports recorded the highest number of orders (667), while Toys recorded the lowest (610).
8. **Delivery Performance:** Konya had the shortest average delivery time (5.95 days), while Istanbul had the longest (6.67 days).
9. **Device Preferences:** Mobile devices accounted for the most orders (2,795), while tablets accounted for the fewest (494).
10. **Revenue by Gender:** Female customers generated the highest revenue (2,474,009.26), followed by male customers (2,381,028.70) and other customers (60,506.61).

## 8. Data Visualizations

Eight visualizations were created using Matplotlib and Seaborn to present the SQL analysis results clearly.

The charts include:

1. Revenue by Product Category
2. Revenue by City
3. Orders by Payment Method
4. Orders by Customer Type
5. Average Customer Rating by Product Category
6. Orders by Product Category
7. Average Delivery Time by City
8. Orders by Device Type

### Chart 1: Revenue by Product Category

![Revenue by Product Category](../charts/chart_1_revenue_by_category.png)

Electronics generated the highest revenue (2,328,806.81), while Books generated the lowest revenue (72,744.52).

### Chart 2: Revenue by City

![Revenue by City](../charts/chart_2_revenue_by_city.png)

Istanbul generated the highest revenue (1,334,122.56), while Eskisehir generated the lowest revenue (178,978.43).

### Chart 3: Orders by Payment Method

![Orders by Payment Method](../charts/chart_3_payment_method.png)

Credit Card was the most commonly used payment method (2,012 orders), while Cash on Delivery was the least used (248 orders).

### Chart 4: Orders by Customer Type

![Orders by Customer Type](../charts/chart_4_customer_type.png)

Returning customers placed more orders (2,990) than new customers (2,010), indicating strong repeat-customer activity.

### Chart 5: Average Customer Rating by Product Category

![Average Customer Rating](../charts/chart_5_average_rating.png)

Books had the highest average customer rating (3.97), while Food had the lowest (3.83).

### Chart 6: Orders by Product Category

![Orders by Product Category](../charts/chart_6_orders_by_category.png)

Sports recorded the highest number of orders (667), while Toys recorded the lowest (610).

### Chart 7: Average Delivery Time by City

![Average Delivery Time by City](../charts/chart_7_delivery_time_by_city.png)

Konya had the shortest average delivery time (5.95 days), while Istanbul had the longest (6.67 days).

### Chart 8: Orders by Device Type

![Orders by Device Type](../charts/chart_8_orders_by_device.png)

Mobile devices accounted for the most orders (2,795), while tablets accounted for the fewest (494).

Each chart includes a descriptive title and labelled axes. A short insight was also documented for each visualization to explain the main pattern observed.

The charts are saved as PNG files in the project's `charts` folder.

## 9. Business Recommendations

Based on the analysis, the following recommendations may help improve business performance:

1. **Strengthen Electronics Sales:** Since Electronics generated the highest revenue, the business can maintain product availability and explore suitable promotions for this category.
2. **Improve Low-Revenue Categories:** Review customer preferences and product offerings in Books, Food, and Beauty to identify opportunities for improvement.
3. **Focus on Customer Retention:** Returning customers placed more orders than new customers. Loyalty programmes and personalized offers may help maintain repeat purchases.
4. **Improve Delivery Operations:** Istanbul recorded the longest average delivery time. The business can review delivery processes and logistics in cities with longer delivery times.
5. **Optimize Mobile Shopping:** Since mobile devices accounted for the most orders, the business can focus on improving the mobile shopping experience.
6. **Review Customer Feedback:** Food had the lowest average rating. Reviewing customer feedback may help identify areas that need improvement.

These recommendations are based on the patterns observed in the dataset and can be considered for further business investigation.

## 10. Conclusion

This project analyzed e-commerce customer behaviour and sales performance using Python and MySQL. A dataset containing 5,000 records and 18 columns was inspected, cleaned, and successfully loaded into a MySQL database.

Ten business questions were answered using SQL, and eight visualizations were created using Matplotlib and Seaborn. The analysis identified important patterns in revenue, product categories, city performance, payment preferences, customer types, ratings, delivery times, and device usage.

The findings show that Electronics generated the highest category revenue, Istanbul recorded the highest city revenue, and mobile devices accounted for the most orders. Returning customers also placed more orders than new customers.

Overall, this project demonstrates how Python, MySQL, and data visualization can be combined to transform raw e-commerce data into useful business insights and recommendations.

## 11. Limitations and Future Scope

### Limitations
- The analysis uses only the records available in the selected dataset.
- The dataset covers the period from January 2023 to March 2024, so it may not represent later customer behaviour.
- The analysis identifies patterns and relationships but does not establish the reasons behind customer decisions.
- Business recommendations are based on the available sales, customer, and delivery information.

### Future Scope
- Analyze sales trends by month and season.
- Study customer spending patterns across age groups.
- Investigate factors related to customer ratings and delivery time.
- Build a dashboard to monitor sales and customer behaviour.
- Use additional datasets to compare performance across longer periods.

## 12. Overall Project Outcome

This project demonstrates how Python and MySQL can be used together to analyze e-commerce data. Python was used for data inspection, cleaning, preparation, and visualization. MySQL was used to store the cleaned dataset and answer business questions.

The analysis covered sales revenue, product categories, customer types, payment methods, cities, delivery times, customer ratings, and device usage. The results were converted into charts to make the findings easier to understand.

The project provides a practical example of a data analysis workflow, from raw dataset preparation to SQL-based analysis and visual reporting.
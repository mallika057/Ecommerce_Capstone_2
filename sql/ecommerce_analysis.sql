CREATE DATABASE ecommerce_capstone2;

SHOW DATABASES;

USE ecommerce_capstone2;

CREATE TABLE ecommerce_customers (
    Order_ID VARCHAR(20) PRIMARY KEY,
    Customer_ID VARCHAR(20),
    Date DATE,
    Age INT,
    Gender VARCHAR(20),
    City VARCHAR(50),
    Product_Category VARCHAR(50),
    Unit_Price DECIMAL(10,2),
    Quantity INT,
    Discount_Amount DECIMAL(10,2),
    Total_Amount DECIMAL(12,2),
    Payment_Method VARCHAR(50),
    Device_Type VARCHAR(20),
    Session_Duration_Minutes INT,
    Pages_Viewed INT,
    Is_Returning_Customer BOOLEAN,
    Delivery_Time_Days INT,
    Customer_Rating INT
);

DESCRIBE ecommerce_customers;

SELECT DATABASE();

SELECT COUNT(*) FROM ecommerce_customers;

SELECT *
FROM ecommerce_customers
LIMIT 5;

SELECT
    ROUND(SUM(Total_Amount), 2) AS Total_Sales_Revenue
FROM ecommerce_customers;

SELECT
    Product_Category,
    ROUND(SUM(Total_Amount), 2) AS Total_Revenue
FROM ecommerce_customers
GROUP BY Product_Category
ORDER BY Total_Revenue DESC;

SELECT
    City,
    ROUND(SUM(Total_Amount), 2) AS Total_Revenue
FROM ecommerce_customers
GROUP BY City
ORDER BY Total_Revenue DESC;

SELECT
    Payment_Method,
    COUNT(*) AS Total_Orders
FROM ecommerce_customers
GROUP BY Payment_Method
ORDER BY Total_Orders DESC;

SELECT
    Is_Returning_Customer,
    COUNT(*) AS Total_Orders
FROM ecommerce_customers
GROUP BY Is_Returning_Customer;

SELECT
    Product_Category,
    ROUND(AVG(Customer_Rating), 2) AS Average_Rating
FROM ecommerce_customers
GROUP BY Product_Category
ORDER BY Average_Rating DESC;

SELECT
    Product_Category,
    COUNT(*) AS Total_Orders
FROM ecommerce_customers
GROUP BY Product_Category
ORDER BY Total_Orders DESC;

SELECT
    City,
    ROUND(AVG(Delivery_Time_Days), 2) AS Average_Delivery_Days
FROM ecommerce_customers
GROUP BY City
ORDER BY Average_Delivery_Days ASC;

SELECT
    Device_Type,
    COUNT(*) AS Total_Orders
FROM ecommerce_customers
GROUP BY Device_Type
ORDER BY Total_Orders DESC;

SELECT
    Gender,
    ROUND(SUM(Total_Amount), 2) AS Total_Revenue
FROM ecommerce_customers
GROUP BY Gender
ORDER BY Total_Revenue DESC;

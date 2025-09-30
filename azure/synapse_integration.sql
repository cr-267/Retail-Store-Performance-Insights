-- azure/synapse_integration.sql
-- Example Synapse SQL script for monthly store sales
SELECT Store_ID, 
       YEAR([Date]) AS Year, 
       MONTH([Date]) AS Month, 
       SUM(Total_Amount) AS Monthly_Sales
FROM retail_sales
GROUP BY Store_ID, YEAR([Date]), MONTH([Date])
ORDER BY Year, Month, Store_ID;

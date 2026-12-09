# Food Delivery Dataset: Data Dictionary

File: `food_delivery_orders.csv` | 5,040 rows | 19 columns | Jan to Nov 2026 | 7 Indian cities

| Column | Type | Description |
|---|---|---|
| order_id | text | Unique order ID (ORD00001...). Should be unique. |
| customer_id | text | Customer ID (CUST0001...) |
| order_date | date | YYYY-MM-DD |
| order_time | text | HH:MM, 24-hour |
| city | text | Hyderabad, Bengaluru, Mumbai, Delhi, Chennai, Pune, Kolkata |
| restaurant_id | int | Restaurant ID |
| restaurant_name | text | Restaurant name |
| cuisine | text | 8 cuisines (Biryani, Pizza, etc.) |
| order_value | number | Food value in INR before discount |
| discount | number | Discount in INR |
| delivery_fee | number | Delivery fee in INR |
| payment_method | text | UPI, Credit Card, Debit Card, Cash on Delivery, Wallet |
| distance_km | number | Restaurant-to-customer distance |
| prep_time_min | int | Restaurant preparation time |
| delivery_time_min | int | Delivery time (blank if order not delivered) |
| delivery_partner_id | text | Rider ID (DP001...) |
| customer_rating | int | 1 to 5 (blank if not delivered) |
| order_status | text | Delivered, Cancelled, Refunded |
| is_raining | Yes/No | Weather flag at order time |

## Intentional data quality issues (to clean in Excel)

| Issue | Where | Count |
|---|---|---|
| Duplicate rows | whole rows (repeated order_id) | 40 |
| Missing values | order_value | 60 |
| Missing values | distance_km | 80 |
| Inconsistent case / trailing spaces | city (e.g. "mumbai", "Delhi ") | ~90 |
| Inconsistent labels | payment_method ("upi", "creditcard", "Cash On Delivery") | ~50 |
| Invalid values | delivery_time_min (-5, 0, 480) | ~15 |
| Expected blanks (not errors) | delivery_time_min, customer_rating for Cancelled/Refunded orders | ~433 |

## Business questions to answer later
1. Which city and cuisine generate the most revenue?
2. What are the peak ordering hours and busiest days?
3. How does rain, distance, or peak hour affect delivery time?
4. Which payment methods are most popular?
5. What is the cancellation/refund rate by city?
6. How does delivery time affect customer ratings?

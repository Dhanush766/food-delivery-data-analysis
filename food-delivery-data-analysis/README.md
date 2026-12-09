# Food Delivery Data Analysis

End-to-end data analysis of 5,000 food delivery orders across 7 Indian cities, using **Excel, MySQL, Python (Pandas, NumPy, Matplotlib, Seaborn) and Power BI**.

> **Note on data:** the dataset is synthetic. I generated it with a seeded Python script to mimic real delivery data, including deliberate quality issues (duplicates, missing values, inconsistent labels, impossible values). Findings describe this dataset, not a real company.

## Business questions
1. Which cities and cuisines drive revenue?
2. When is demand highest, and how does it vary by weekday?
3. What slows down delivery (distance, rain, peak hours)?
4. Does delivery speed affect customer ratings?
5. How do cancellations, refunds and payment methods vary?

## Tools and workflow
| Step | Tool | Output |
|---|---|---|
| Data generation | Python | `data/raw/food_delivery_orders.csv` (5,040 rows) |
| Cleaning | Excel + pandas | `data/cleaned/food_delivery_cleaned.csv` (5,000 rows) |
| SQL analysis | MySQL 8 | `sql/` (12 queries: joins-free aggregations, CTEs, window functions) |
| EDA and charts | Python | `python/02_analysis.py`, `images/` |
| Dashboard | Power BI | `powerbi/` guide with DAX measures |

## Data cleaning summary
- Removed **40 duplicate rows** (5,040 to 5,000)
- Standardised **city** and **payment method** labels (e.g. "mumbai", "Delhi ", "creditcard")
- Set **15 impossible delivery times** (-5, 0, 480 min) to missing
- Imputed **59 missing order values** and **79 missing distances** using the median of the same city and cuisine
- Engineered columns: `net_order_value`, `revenue`, `order_hour`, `time_of_day`, `day_of_week`, `delivery_speed`

## Key insights
| KPI | Value |
|---|---|
| Orders / delivered | 5,000 / 4,570 |
| Revenue (delivered) | INR 18.3 lakh |
| Avg order value | INR 373 |
| Avg delivery time | 33.5 min |
| Avg rating | 3.73 / 5 |
| Cancellation / refund rate | 5.5% / 3.1% |

1. **Mumbai and Bengaluru lead revenue** (18.1% and 16.7% share), mainly through higher order values (about INR 472 vs INR 254 in Kolkata). Order counts are similar across cities, so value per order drives the gap.
2. **Pizza earns the most revenue** (INR 3.36 lakh) thanks to a high average order of INR 585, even though it is not the most ordered cuisine. North Indian has the most orders.
3. **Demand peaks at dinner and weekend lunch.** The busiest hours are 8pm (679 orders), 7pm and 1pm. Saturday 1pm and Thursday/Friday 7pm are the hottest slots.
4. **Distance is the main delivery-time driver** (correlation 0.86). Rain adds about 10 minutes (42.1 vs 32.0), and peak hours add about 8 minutes (38.8 vs 30.7). Restaurant prep time has almost no relationship with delivery time here.
5. **Slow deliveries hurt ratings sharply.** Orders over 45 minutes average 2.6 stars vs about 4.0 for faster orders, and 42% of slow orders get a 1 or 2 star rating.
6. **UPI is the top payment method** (44.5%), followed by Cash on Delivery (17.5%).
7. **Cancellations are fairly even by city** (4.8% in Pune to 6.4% in Mumbai). The top 20% of customers contribute 37% of revenue.

## Recommendations
- Add rider capacity or surge incentives at 7 to 9pm and weekend lunch.
- Add a rain buffer to ETAs and consider rain incentives for riders.
- Cap delivery radius, or add dark kitchens, to reduce the 9+ km orders that drive slow deliveries and low ratings.
- Promote high-ticket cuisines (pizza, biryani) in lower-value cities like Kolkata and Pune.

## Charts
| | |
|---|---|
| ![](images/01_revenue_by_city.png) | ![](images/02_revenue_by_cuisine.png) |
| ![](images/03_orders_by_hour.png) | ![](images/04_monthly_revenue.png) |
| ![](images/05_demand_heatmap.png) | ![](images/06_delivery_time_drivers.png) |
| ![](images/07_rating_by_speed.png) | ![](images/09_cancel_refund_by_city.png) |

## How to run
```bash
pip install -r requirements.txt
python python/01_clean_data.py     # raw -> cleaned CSV
python python/02_analysis.py       # KPIs + charts
```
MySQL: run `sql/01_schema_and_load.sql`, then `sql/02_analysis_queries.sql`.
Power BI: follow `powerbi/powerbi_dashboard_guide.md`.

## Repository structure
```
data/raw/        original CSV
data/cleaned/    cleaned CSV and summary tables
sql/             MySQL schema + analysis queries
python/          cleaning and analysis scripts
images/          charts
powerbi/         dashboard guide (add your .pbix and screenshot here)
docs/            data dictionary, Excel steps, resume and interview notes
```

## Author
Your Name | [LinkedIn](https://linkedin.com/in/your-profile) | [GitHub](https://github.com/your-username)

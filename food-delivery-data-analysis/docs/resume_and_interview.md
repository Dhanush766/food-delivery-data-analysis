# Resume and Interview Notes

## Resume: project entry
**Food Delivery Data Analysis** | Excel, MySQL, Python (Pandas, NumPy, Matplotlib, Seaborn), Power BI | [GitHub link]

- Cleaned and analysed a 5,000-order food delivery dataset: removed duplicates, standardised labels, handled missing and invalid values in Excel and Pandas.
- Wrote 12 MySQL queries using CTEs and window functions (RANK, LAG, NTILE) to analyse revenue, growth, customer segments and rider performance.
- Found that distance drives delivery time (r = 0.86), rain adds about 10 minutes, and orders slower than 45 minutes average 2.6 stars vs 4.0, then recommended rider-capacity and delivery-radius changes.
- Built 9 Matplotlib/Seaborn visualisations and an interactive Power BI dashboard with DAX measures (revenue, MoM growth, cancellation rate).

Short version (one line for a crowded resume):
- Analysed 5,000 food delivery orders with Excel, MySQL, Python and Power BI; identified delivery-time drivers and a rating drop from 4.0 to 2.6 for slow deliveries.

Be upfront that the data is synthetic if asked (it says so in the README). Interviewers respect that more than being caught later.

## GitHub profile
- Repo name: `food-delivery-data-analysis`
- Description: "End-to-end food delivery analysis using Excel, MySQL, Python and Power BI"
- Topics: `data-analysis`, `sql`, `python`, `pandas`, `power-bi`, `excel`, `eda`, `data-visualization`
- Pin it on your profile.

## 60-second explanation
"I analysed 5,000 food delivery orders across seven cities. I cleaned the data in Excel and Pandas, wrote MySQL queries for revenue, growth and customer segments, explored it in Python, and built a Power BI dashboard. The main finding was that delivery time depends mostly on distance, rain and peak hours, and that deliveries over 45 minutes drop the average rating from about 4.0 to 2.6. I recommended extra rider capacity at 7 to 9pm and capping delivery radius."

## Likely interview questions
1. **How did you handle missing values?** Order value and distance were missing in about 1 to 2% of rows, so I imputed the median of the same city and cuisine, which avoids outlier distortion. Delivery time and rating blanks for cancelled orders are valid, so I left them.
2. **Why median, not mean?** Order values are right-skewed, so the mean is pulled up by large orders.
3. **Why filter to delivered orders for revenue?** Cancelled and refunded orders did not produce revenue.
4. **Difference between WHERE and HAVING?** WHERE filters rows before grouping, HAVING filters groups after aggregation. (Used in the rider query.)
5. **Explain a window function you used.** `LAG` for month-over-month growth, `RANK` to find top cuisines per city, `NTILE(5)` to split customers into spend quintiles.
6. **Correlation vs causation?** Distance and delivery time correlate at 0.86, which makes sense physically, but the rating drop for slow orders is an association only; other factors could also explain it.
7. **What would you do with real data?** Join rider, restaurant and customer tables, test insights statistically, and track metrics over time.
8. **Why 'is_weekend' and 'time_of_day' columns?** Feature engineering to make demand patterns easy to slice in SQL and Power BI.
9. **What are the limitations?** Synthetic data, a single year, no cost or profit data, no customer demographics.
10. **What is a DAX measure vs calculated column?** A measure is calculated at query time in the filter context, a calculated column is stored per row.

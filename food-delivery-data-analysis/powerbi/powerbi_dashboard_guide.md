# Power BI Dashboard Guide

Build this in Power BI Desktop (free, Windows). Save the file as `powerbi/food_delivery_dashboard.pbix` and export a screenshot to `images/powerbi_dashboard.png` for the README.

## 1. Load data
1. Home > Get data > Text/CSV > `data/cleaned/food_delivery_cleaned.csv` > Transform Data.
2. In Power Query check types: `order_date` = Date, `order_hour` = Whole number, money columns = Fixed decimal number, `delivery_time_min` and `customer_rating` = Whole number. Close & Apply.

## 2. Date table (for time intelligence)
Modeling > New table:

```DAX
DateTable = CALENDAR(DATE(2026,1,1), DATE(2026,12,31))
```
Add columns:
```DAX
Month Name = FORMAT(DateTable[Date], "MMM")
Month No   = MONTH(DateTable[Date])
```
Relate `DateTable[Date]` to `food_delivery_cleaned[order_date]` (one to many). Sort `Month Name` by `Month No`.

## 3. Measures
```DAX
Total Orders      = COUNTROWS(food_delivery_cleaned)
Delivered Orders  = CALCULATE([Total Orders], food_delivery_cleaned[order_status] = "Delivered")
Total Revenue     = CALCULATE(SUM(food_delivery_cleaned[revenue]), food_delivery_cleaned[order_status] = "Delivered")
Avg Order Value   = CALCULATE(AVERAGE(food_delivery_cleaned[net_order_value]), food_delivery_cleaned[order_status] = "Delivered")
Avg Delivery Time = AVERAGE(food_delivery_cleaned[delivery_time_min])
Avg Rating        = AVERAGE(food_delivery_cleaned[customer_rating])
Cancel Rate %     = DIVIDE(CALCULATE([Total Orders], food_delivery_cleaned[order_status] = "Cancelled"), [Total Orders])
Refund Rate %     = DIVIDE(CALCULATE([Total Orders], food_delivery_cleaned[order_status] = "Refunded"), [Total Orders])
Revenue Prev Month = CALCULATE([Total Revenue], DATEADD(DateTable[Date], -1, MONTH))
Revenue MoM %      = DIVIDE([Total Revenue] - [Revenue Prev Month], [Revenue Prev Month])
```

## 4. Page layout (16:9)

| Area | Visual | Fields |
|---|---|---|
| Top row | 6 KPI cards | Total Revenue, Delivered Orders, Avg Order Value, Avg Delivery Time, Avg Rating, Cancel Rate % |
| Left top | Clustered bar | Axis: city, Values: Total Revenue |
| Middle top | Line chart | Axis: Month Name, Values: Total Revenue |
| Right top | Donut | Legend: payment_method, Values: Total Orders |
| Left bottom | Bar | Axis: cuisine, Values: Total Revenue |
| Middle bottom | Column | Axis: order_hour, Values: Total Orders |
| Right bottom | Matrix heatmap | Rows: day_of_week, Columns: order_hour, Values: Total Orders (conditional formatting > background colour scale) |
| Left side | Slicers | city, cuisine, month, order_status |

Sort `day_of_week` Monday to Sunday with a helper column in Power Query (or `SWITCH` in DAX).

## 5. Finishing touches
- Title: "Food Delivery Performance Dashboard".
- Use one colour theme (View > Themes) and align visuals to a grid.
- Add a second page "Delivery & Customer Experience": scatter (distance vs delivery time), bar of avg rating by `delivery_speed`, and rain vs no-rain delivery time.
- Test the slicers: selecting one city should update every visual.
- Publish to Power BI Service only if you have an account; otherwise a screenshot plus the .pbix in the repo is enough.

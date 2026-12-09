# Excel Cleaning Steps (manual version of `python/01_clean_data.py`)

Open `data/raw/food_delivery_orders.csv` in Excel (Data > From Text/CSV), then save as `.xlsx`.

| # | Problem | Fix in Excel |
|---|---|---|
| 1 | 40 duplicate rows | Select all > Data > Remove Duplicates > untick nothing (all columns). Expect 40 removed, 5,000 left. |
| 2 | `city` casing and spaces | Helper column `=PROPER(TRIM(E2))`, copy, Paste Values over the original. |
| 3 | `payment_method` labels | Find & Replace: `upi` to `UPI`, `creditcard` to `Credit Card`, `Cash On Delivery` to `Cash on Delivery`. (Find & Replace is case-insensitive, so tick "Match case".) |
| 4 | Missing `order_value`, `distance_km` | Filter blanks (Ctrl+Shift+L > Blanks). Fill with the median of the same city and cuisine, e.g. `=MEDIAN(IF(($E$2:$E$5001=E2)*($H$2:$H$5001=H2), $I$2:$I$5001))` (Ctrl+Shift+Enter in older Excel). |
| 5 | Invalid `delivery_time_min` (-5, 0, 480) | Filter the column: values below 1 or above 180 > clear the cells. |
| 6 | Blank delivery time and rating on Cancelled/Refunded | Leave blank. These are valid. |
| 7 | New columns | `net_order_value =I2-J2`, `revenue =net_order_value+K2`, `order_hour =VALUE(LEFT(D2,2))`, `day_of_week =TEXT(C2,"dddd")`, `month =TEXT(C2,"yyyy-mm")`. |
| 8 | Quick checks | Pivot Table: revenue by city, orders by hour. Conditional formatting to spot outliers. |

Excel and the Python script should give the same row count (5,000). Mention both in interviews: "I cleaned it in Excel first, then automated the same logic in pandas."

# HimalMart Retail Pvt. Ltd. – Source Data Dictionary

All data is fictional and generated for teaching. Amounts are in Nepali rupees (NPR).
The files are **raw exports**: they have not been cleaned. Do not edit them by hand.

## 1. sales_transactions.csv (POS export, Jan 2024 – Dec 2025)

One row per invoice line. Returns are separate lines with invoice numbers starting `RET-`.

| Column | Description |
| --- | --- |
| invoice_no | Invoice number (`INV-yyyy-nnnnnnn`) or return number (`RET-…`) |
| line_no | Line number within the invoice |
| invoice_datetime | Date and time of sale |
| store_code | Store that made or fulfilled the sale (see stores.xlsx) |
| customer_id | Loyalty customer ID; walk-in customers have no ID |
| product_sku | Product code (see products.json) |
| quantity | Units sold; negative for returns |
| unit_price | Selling price per unit before discount (NPR) |
| discount_pct | Discount on the line, in percent |
| payment_method | How the customer paid |
| sales_channel | In-store or Online |

Business rules:
- gross_amount = quantity × unit_price
- discount_amount = gross_amount × discount_pct / 100
- net_amount = gross_amount − discount_amount
- cost_amount = quantity × unit_cost (from products.json)

## 2. sales_transactions_increment.csv (issued in week 3)

Same columns as sales_transactions.csv. Contains January 2026 sales. The POS export
window overlaps the earlier export, so some rows were already delivered before.

## 3. products.json (product catalogue service)

Nested JSON. Top-level key `products` holds a list of products:

| Field | Description |
| --- | --- |
| sku | Product code |
| product_name | Product name |
| category.name, category.sub_category | Category and sub-category |
| brand | Brand |
| pricing.list_price_npr | Current list price |
| pricing.unit_cost_npr | Purchase cost per unit |
| pricing.vat_applicable | Whether VAT applies |
| supplier.supplier_id, supplier.name, supplier.city | Supplier |
| is_active | Whether the product is still sold |
| updated_at | When the record was last changed; if a SKU appears more than once, the latest record is correct |

## 4. customers.csv (CRM export)

| Column | Description |
| --- | --- |
| customer_id | Loyalty customer ID |
| full_name, phone, email | Personal data – must NOT appear in the reporting mart |
| gender | Gender |
| date_of_birth | Date of birth (use it to derive age group) |
| city, province | Home city and province |
| join_date | Date the customer joined the loyalty programme |
| loyalty_tier | Silver, Gold or Platinum |

## 5. stores.xlsx (head-office spreadsheet)

Sheet `stores`: store_code, store_name, city, province, store_type, opening_date, size_sqft, manager.

Sheet `monthly_targets`: store_code, month, target_sales_npr (net sales target for that store and month).

## 6. nepal_holidays.csv

holiday_date, holiday_name, holiday_type (National, Festival, Dashain, Tihar).
Dates are approximate Gregorian equivalents, for teaching only.

## 7. customer_reviews.csv (bonus tasks only)

review_id, customer_id, product_sku, review_date, rating (1–5), review_text.

## 8. Nepal Rastra Bank forex API (optional)

`https://www.nrb.org.np/api/forex/v1/rates?page=1&per_page=100&from=2024-01-01&to=2024-01-31`
Returns daily buy and sell rates per currency in JSON, with pagination.

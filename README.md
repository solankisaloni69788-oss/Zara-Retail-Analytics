
# Zara Global Retail Analytics

End-to-end analysis of **6.4 million transaction lines** from **35 Zara stores in 7 countries** (January 2023 to March 2025), using SQL, Power BI, Python and Generative AI.

## Power BI Dashboard

**[Download the .pbix file](https://github.com/solankisaloni69788-oss/Zara-Retail-Analytics/releases/latest)**

## Business problem

Which stores, products, discounts and customers drive profit, and where is it being lost?

The project helps to:

- compare store and country performance in one currency (USD)
- measure what discount campaigns cost in gross margin
- understand returns, repeat customers and customer value
- automate a weekly store performance alert

## Headline numbers

| Gross sales | Net sales | Gross margin | Return rate (units) | Repeat rate |
|---|---|---|---|---|
| $299.2M | $282.5M | 61.3% | 5.6% | 73.9% |

## Key insights

| Area | Finding |
|---|---|
| Countries | China ($75.4M) and the United States ($75.0M) give 53% of net sales |
| Season | December brings about 19% of yearly sales; 2024 grew 12.9% over 2023 |
| Discounts | Gross margin falls from 65.8% at full price to 19.5% at 60% off |
| Campaigns | 20% to 45% campaigns added margin, except the 40% New Year sale; 50% and 60% sales lost margin |
| Customers | Champions and Loyal customers (45%) give 68.8% of net sales |
| Returns | Discounted items are not returned more often than full-price items |
| Store timing | Saturday and Sunday each sell about twice a weekday |

## Recommendations

1. Protect full-price selling and use 50% to 60% discounts only to clear slow stock.
2. Reward Champions and Loyal customers, and win back At Risk customers.
3. Plan staff for weekends and the 4 pm to 9 pm peak.
4. Review weak stores every week using the automated alert.

## Project workflow

```mermaid
flowchart LR
    A[Raw CSV files] --> B[SQL analysis]
    A --> C[Power BI dashboard]
    A --> D[Python EDA]
    B --> E[Generative AI]
    D --> E
    B --> F[Insights report]
    C --> F
    D --> F
    E --> F
```

## Project parts

### 1. SQL analysis ([folder](SQL%20PART%201))
MySQL queries for 10 business questions: store ranking, monthly trend, discount margin, campaigns, products, returns, customer behaviour, RFM segments, cohort retention and staff productivity.

**Skills:** joins, CTEs, window functions, views, date functions.

### 2. Interactive dashboard ([download](https://github.com/solankisaloni69788-oss/Zara-Retail-Analytics/releases/latest))
Pages for sales overview, product performance, discounts and campaigns, customers, returns, and stores and staff, with a store drill-through page.

**Skills:** data modelling, Power Query, DAX.

### 3. Exploratory data analysis ([folder](PYTHON%20WORK%20PART%203))
Data-quality checks, cleaning, feature creation, customer segmentation and charts.

**Skills:** Pandas, NumPy, Matplotlib, Seaborn.

### 4. Generative AI and automation ([folder](GENERATIVE%20AI%20PART%204))
- Three prompt versions for a discount plan (zero-shot, role with context, few-shot)
- Translation quality check on 20 product names
- Text-to-SQL testing and fixes
- A Python script that flags stores with a sales drop above 10% or a return rate above 7%

## Reports

- [Project presentation](ZARA_CAPSTONE_FINAL_PPT.pptx)
- [Summary insights report](Zara_Summary_Report_Saloni.pdf)

## Data cleaning

- Removed 1,371 duplicate return rows
- Converted all amounts to USD (EUR 1.08, GBP 1.27, CNY 0.14)
- Translated country and city names to English
- Filled blank sizes and colours

## Data

The raw dataset (Global Fashion Retail) is not included because it is about 1 GB and contains customer personal data.

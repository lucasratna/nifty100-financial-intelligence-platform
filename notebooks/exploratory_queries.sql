-- ====================================================
-- Exploratory Queries - Sprint 1
-- Nifty100 Financial Intelligence Platform
-- ====================================================

-- 1. Total Companies
SELECT COUNT(*) AS total_companies
FROM companies;

--------------------------------------------------------

-- 2. Top 10 Companies by Market Cap (Latest Year)

SELECT company_id,
       year,
       market_cap_crore
FROM market_cap
ORDER BY market_cap_crore DESC
LIMIT 10;

--------------------------------------------------------

-- 3. Top 10 Companies by Net Profit

SELECT company_id,
       year,
       net_profit
FROM profitandloss
ORDER BY net_profit DESC
LIMIT 10;

--------------------------------------------------------

-- 4. Highest Sales

SELECT company_id,
       year,
       sales
FROM profitandloss
ORDER BY sales DESC
LIMIT 10;

--------------------------------------------------------

-- 5. Highest Return on Equity

SELECT company_id,
       year,
       return_on_equity_pct
FROM financial_ratios
ORDER BY return_on_equity_pct DESC
LIMIT 10;

--------------------------------------------------------

-- 6. Sector-wise Company Count

SELECT broad_sector,
       COUNT(*) AS total_companies
FROM sectors
GROUP BY broad_sector
ORDER BY total_companies DESC;

--------------------------------------------------------

-- 7. Companies with Highest Debt

SELECT company_id,
       year,
       borrowings
FROM balancesheet
ORDER BY borrowings DESC
LIMIT 10;

--------------------------------------------------------

-- 8. Companies with Highest Cash Flow

SELECT company_id,
       year,
       net_cash_flow
FROM cashflow
ORDER BY net_cash_flow DESC
LIMIT 10;

--------------------------------------------------------

-- 9. Latest Stock Prices

SELECT company_id,
       MAX(date) AS latest_date,
       MAX(close_price) AS latest_price
FROM stock_prices
GROUP BY company_id;

--------------------------------------------------------

-- 10. Total Rows in Every Table

SELECT 'companies' AS table_name,
COUNT(*) FROM companies

UNION ALL

SELECT 'profitandloss',
COUNT(*) FROM profitandloss

UNION ALL

SELECT 'balancesheet',
COUNT(*) FROM balancesheet

UNION ALL

SELECT 'cashflow',
COUNT(*) FROM cashflow

UNION ALL

SELECT 'financial_ratios',
COUNT(*) FROM financial_ratios

UNION ALL

SELECT 'market_cap',
COUNT(*) FROM market_cap

UNION ALL

SELECT 'stock_prices',
COUNT(*) FROM stock_prices

UNION ALL

SELECT 'analysis',
COUNT(*) FROM analysis

UNION ALL

SELECT 'documents',
COUNT(*) FROM documents

UNION ALL

SELECT 'prosandcons',
COUNT(*) FROM prosandcons

UNION ALL

SELECT 'peer_groups',
COUNT(*) FROM peer_groups

UNION ALL

SELECT 'sectors',
COUNT(*) FROM sectors;
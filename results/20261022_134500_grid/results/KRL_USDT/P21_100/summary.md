# EMA Hourly Continuation — KRL/USDT P21_100

**Symbol:** KRL/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 184 |
| net_profit_factor | 0.3395 |
| net_win_rate | 0.4185 |
| gross_profit_factor | 1.0175 |
| gross_win_rate | 0.5054 |
| sharpe_ratio | -5.7773 |
| sortino_ratio | -1.5039 |
| max_drawdown | 0.6581 |
| cagr | -0.5404 |
| net_avg_win | 43.7354 |
| net_avg_loss | -92.7078 |
| avg_hold_time_bars | 28.7554 |
| exposure | 0.4409 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SYRUP/USDT P34_89

**Symbol:** SYRUP/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 328 |
| net_profit_factor | 0.6930 |
| net_win_rate | 0.5122 |
| gross_profit_factor | 1.0922 |
| gross_win_rate | 0.5274 |
| sharpe_ratio | -2.6013 |
| sortino_ratio | -0.8990 |
| max_drawdown | 0.4912 |
| cagr | -0.3474 |
| net_avg_win | 59.8469 |
| net_avg_loss | -90.6730 |
| avg_hold_time_bars | 10.7652 |
| exposure | 0.2918 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

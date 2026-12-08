# EMA Hourly Continuation — SYRUP/USDT P55_89

**Symbol:** SYRUP/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 325 |
| net_profit_factor | 0.6078 |
| net_win_rate | 0.5015 |
| gross_profit_factor | 1.0870 |
| gross_win_rate | 0.5231 |
| sharpe_ratio | -3.6409 |
| sortino_ratio | -1.2493 |
| max_drawdown | 0.6057 |
| cagr | -0.4534 |
| net_avg_win | 53.7963 |
| net_avg_loss | -89.0500 |
| avg_hold_time_bars | 4.8831 |
| exposure | 0.1312 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

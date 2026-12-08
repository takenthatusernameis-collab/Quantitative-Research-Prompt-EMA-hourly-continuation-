# EMA Hourly Continuation — PONKE/USDT P12_20

**Symbol:** PONKE/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 921 |
| net_profit_factor | 0.3526 |
| net_win_rate | 0.3485 |
| gross_profit_factor | 0.7668 |
| gross_win_rate | 0.3735 |
| sharpe_ratio | -15.5773 |
| sortino_ratio | -9.0862 |
| max_drawdown | 0.9983 |
| cagr | -0.9900 |
| net_avg_win | 16.9346 |
| net_avg_loss | -25.6978 |
| avg_hold_time_bars | 2.6254 |
| exposure | 0.1999 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

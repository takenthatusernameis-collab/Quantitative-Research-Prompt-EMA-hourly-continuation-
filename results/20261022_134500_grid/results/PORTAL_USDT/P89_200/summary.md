# EMA Hourly Continuation — PORTAL/USDT P89_200

**Symbol:** PORTAL/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 255 |
| net_profit_factor | 0.6714 |
| net_win_rate | 0.4980 |
| gross_profit_factor | 0.9976 |
| gross_win_rate | 0.5020 |
| sharpe_ratio | -2.5855 |
| sortino_ratio | -0.7895 |
| max_drawdown | 0.4272 |
| cagr | -0.3133 |
| net_avg_win | 64.7342 |
| net_avg_loss | -95.6627 |
| avg_hold_time_bars | 10.9137 |
| exposure | 0.2319 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PORTAL/USDT P21_200

**Symbol:** PORTAL/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.7431 |
| net_win_rate | 0.4982 |
| gross_profit_factor | 0.9797 |
| gross_win_rate | 0.4982 |
| sharpe_ratio | -2.0021 |
| sortino_ratio | -0.6400 |
| max_drawdown | 0.3715 |
| cagr | -0.2591 |
| net_avg_win | 71.1058 |
| net_avg_loss | -94.9976 |
| avg_hold_time_bars | 25.7855 |
| exposure | 0.5909 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

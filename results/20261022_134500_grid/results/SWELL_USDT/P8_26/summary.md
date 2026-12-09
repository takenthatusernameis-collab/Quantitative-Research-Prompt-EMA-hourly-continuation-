# EMA Hourly Continuation — SWELL/USDT P8_26

**Symbol:** SWELL/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 785 |
| net_profit_factor | 0.4083 |
| net_win_rate | 0.3771 |
| gross_profit_factor | 0.7503 |
| gross_win_rate | 0.3873 |
| sharpe_ratio | -11.7810 |
| sortino_ratio | -6.2990 |
| max_drawdown | 0.9858 |
| cagr | -0.9543 |
| net_avg_win | 22.9738 |
| net_avg_loss | -34.0581 |
| avg_hold_time_bars | 4.7261 |
| exposure | 0.3092 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

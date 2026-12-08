# EMA Hourly Continuation — ORAI/USDT P8_12

**Symbol:** ORAI/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 950 |
| net_profit_factor | 0.2978 |
| net_win_rate | 0.3505 |
| gross_profit_factor | 0.7231 |
| gross_win_rate | 0.3716 |
| sharpe_ratio | -16.3436 |
| sortino_ratio | -9.6838 |
| max_drawdown | 0.9991 |
| cagr | -0.9941 |
| net_avg_win | 12.7261 |
| net_avg_loss | -23.0614 |
| avg_hold_time_bars | 2.1442 |
| exposure | 0.1698 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

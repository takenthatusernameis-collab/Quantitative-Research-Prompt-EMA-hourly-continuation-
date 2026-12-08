# EMA Hourly Continuation — XAVA/USDT P8_12

**Symbol:** XAVA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 884 |
| net_profit_factor | 0.0534 |
| net_win_rate | 0.1674 |
| gross_profit_factor | 0.4094 |
| gross_win_rate | 0.2658 |
| sharpe_ratio | -26.8183 |
| sortino_ratio | -18.1528 |
| max_drawdown | 1.0000 |
| cagr | -1.0000 |
| net_avg_win | 3.8089 |
| net_avg_loss | -14.3529 |
| avg_hold_time_bars | 2.9208 |
| exposure | 0.2152 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

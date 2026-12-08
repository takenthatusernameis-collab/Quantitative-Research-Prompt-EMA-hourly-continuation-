# EMA Hourly Continuation — COOKIE/USDT P144_200

**Symbol:** COOKIE/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.4613 |
| net_win_rate | 0.4372 |
| gross_profit_factor | 0.8767 |
| gross_win_rate | 0.4589 |
| sharpe_ratio | -5.0111 |
| sortino_ratio | -1.4602 |
| max_drawdown | 0.6319 |
| cagr | -0.5108 |
| net_avg_win | 52.9357 |
| net_avg_loss | -89.1572 |
| avg_hold_time_bars | 4.0996 |
| exposure | 0.0789 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

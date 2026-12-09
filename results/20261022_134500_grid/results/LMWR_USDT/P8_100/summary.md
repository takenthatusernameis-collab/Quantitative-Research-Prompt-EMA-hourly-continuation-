# EMA Hourly Continuation — LMWR/USDT P8_100

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 480 |
| net_profit_factor | 0.4895 |
| net_win_rate | 0.4396 |
| gross_profit_factor | 0.7791 |
| gross_win_rate | 0.4479 |
| sharpe_ratio | -6.2209 |
| sortino_ratio | -2.5819 |
| max_drawdown | 0.8315 |
| cagr | -0.7129 |
| net_avg_win | 37.2250 |
| net_avg_loss | -59.6448 |
| avg_hold_time_bars | 15.2479 |
| exposure | 0.6099 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TOSHI/USDT P8_26

**Symbol:** TOSHI/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 849 |
| net_profit_factor | 0.4864 |
| net_win_rate | 0.4476 |
| gross_profit_factor | 0.8760 |
| gross_win_rate | 0.4700 |
| sharpe_ratio | -9.4597 |
| sortino_ratio | -5.2124 |
| max_drawdown | 0.9723 |
| cagr | -0.9245 |
| net_avg_win | 24.2214 |
| net_avg_loss | -40.3453 |
| avg_hold_time_bars | 3.9835 |
| exposure | 0.2795 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

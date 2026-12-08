# EMA Hourly Continuation — HMSTR/USDT P8_89

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.5952 |
| net_win_rate | 0.4757 |
| gross_profit_factor | 0.9798 |
| gross_win_rate | 0.4919 |
| sharpe_ratio | -3.7720 |
| sortino_ratio | -1.2499 |
| max_drawdown | 0.5948 |
| cagr | -0.4610 |
| net_avg_win | 57.1206 |
| net_avg_loss | -87.0864 |
| avg_hold_time_bars | 27.8026 |
| exposure | 0.7159 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

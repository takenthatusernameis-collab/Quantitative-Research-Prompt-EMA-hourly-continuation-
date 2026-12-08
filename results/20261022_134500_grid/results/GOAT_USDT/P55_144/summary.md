# EMA Hourly Continuation — GOAT/USDT P55_144

**Symbol:** GOAT/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 264 |
| net_profit_factor | 0.5728 |
| net_win_rate | 0.4659 |
| gross_profit_factor | 0.8962 |
| gross_win_rate | 0.4735 |
| sharpe_ratio | -3.7464 |
| sortino_ratio | -1.1591 |
| max_drawdown | 0.5366 |
| cagr | -0.4232 |
| net_avg_win | 58.0274 |
| net_avg_loss | -88.3689 |
| avg_hold_time_bars | 12.5417 |
| exposure | 0.2737 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

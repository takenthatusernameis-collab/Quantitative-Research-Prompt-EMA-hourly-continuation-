# EMA Hourly Continuation — FORT/USDT P34_100

**Symbol:** FORT/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 375 |
| net_profit_factor | 0.4935 |
| net_win_rate | 0.4080 |
| gross_profit_factor | 0.8338 |
| gross_win_rate | 0.4160 |
| sharpe_ratio | -6.4422 |
| sortino_ratio | -2.3455 |
| max_drawdown | 0.8038 |
| cagr | -0.6846 |
| net_avg_win | 50.7277 |
| net_avg_loss | -70.8489 |
| avg_hold_time_bars | 9.2907 |
| exposure | 0.2880 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

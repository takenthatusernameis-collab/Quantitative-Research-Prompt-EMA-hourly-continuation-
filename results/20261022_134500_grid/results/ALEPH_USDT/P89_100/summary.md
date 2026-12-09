# EMA Hourly Continuation — ALEPH/USDT P89_100

**Symbol:** ALEPH/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.2259 |
| net_win_rate | 0.3648 |
| gross_profit_factor | 0.7338 |
| gross_win_rate | 0.4365 |
| sharpe_ratio | -9.1556 |
| sortino_ratio | -3.1472 |
| max_drawdown | 0.8958 |
| cagr | -0.8069 |
| net_avg_win | 23.3101 |
| net_avg_loss | -59.2796 |
| avg_hold_time_bars | 3.9023 |
| exposure | 0.0998 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GIGA/USDT P89_100

**Symbol:** GIGA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 335 |
| net_profit_factor | 0.2885 |
| net_win_rate | 0.3612 |
| gross_profit_factor | 0.6937 |
| gross_win_rate | 0.3881 |
| sharpe_ratio | -9.2351 |
| sortino_ratio | -3.2871 |
| max_drawdown | 0.8986 |
| cagr | -0.8093 |
| net_avg_win | 30.1156 |
| net_avg_loss | -59.0176 |
| avg_hold_time_bars | 2.7254 |
| exposure | 0.0755 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

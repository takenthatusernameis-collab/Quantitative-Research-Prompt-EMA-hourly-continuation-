# EMA Hourly Continuation — XAVA/USDT P89_100

**Symbol:** XAVA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 258 |
| net_profit_factor | 0.1036 |
| net_win_rate | 0.2287 |
| gross_profit_factor | 0.6144 |
| gross_win_rate | 0.3488 |
| sharpe_ratio | -12.2197 |
| sortino_ratio | -4.1979 |
| max_drawdown | 0.9623 |
| cagr | -0.9081 |
| net_avg_win | 18.8427 |
| net_avg_loss | -53.9278 |
| avg_hold_time_bars | 3.8643 |
| exposure | 0.0831 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

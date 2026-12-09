# EMA Hourly Continuation — AVAIL/USDT P12_100

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.4102 |
| net_win_rate | 0.3883 |
| gross_profit_factor | 0.6487 |
| gross_win_rate | 0.3995 |
| sharpe_ratio | -7.8441 |
| sortino_ratio | -3.1361 |
| max_drawdown | 0.8896 |
| cagr | -0.7882 |
| net_avg_win | 35.6156 |
| net_avg_loss | -55.1014 |
| avg_hold_time_bars | 14.0497 |
| exposure | 0.5187 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — WELL/USDT P50_55

**Symbol:** WELL/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.1948 |
| net_win_rate | 0.3342 |
| gross_profit_factor | 0.6119 |
| gross_win_rate | 0.4064 |
| sharpe_ratio | -11.4215 |
| sortino_ratio | -4.3908 |
| max_drawdown | 0.9609 |
| cagr | -0.9057 |
| net_avg_win | 18.5928 |
| net_avg_loss | -47.9122 |
| avg_hold_time_bars | 2.7674 |
| exposure | 0.0862 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

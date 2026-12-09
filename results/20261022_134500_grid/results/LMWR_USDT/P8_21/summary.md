# EMA Hourly Continuation — LMWR/USDT P8_21

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 966 |
| net_profit_factor | 0.3334 |
| net_win_rate | 0.3654 |
| gross_profit_factor | 0.7235 |
| gross_win_rate | 0.3923 |
| sharpe_ratio | -15.8699 |
| sortino_ratio | -9.4643 |
| max_drawdown | 0.9989 |
| cagr | -0.9929 |
| net_avg_win | 14.1504 |
| net_avg_loss | -24.4431 |
| avg_hold_time_bars | 3.2443 |
| exposure | 0.2612 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

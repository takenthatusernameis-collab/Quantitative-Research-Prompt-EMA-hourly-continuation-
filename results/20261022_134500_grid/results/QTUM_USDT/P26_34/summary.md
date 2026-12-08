# EMA Hourly Continuation — QTUM/USDT P26_34

**Symbol:** QTUM/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 477 |
| net_profit_factor | 0.3282 |
| net_win_rate | 0.3962 |
| gross_profit_factor | 0.9637 |
| gross_win_rate | 0.4675 |
| sharpe_ratio | -10.3072 |
| sortino_ratio | -4.3929 |
| max_drawdown | 0.9541 |
| cagr | -0.8927 |
| net_avg_win | 24.6387 |
| net_avg_loss | -49.2594 |
| avg_hold_time_bars | 4.7778 |
| exposure | 0.1899 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

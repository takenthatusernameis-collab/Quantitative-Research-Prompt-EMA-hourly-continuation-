# EMA Hourly Continuation — MAVIA/USDT P12_21

**Symbol:** MAVIA/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 913 |
| net_profit_factor | 0.3051 |
| net_win_rate | 0.3790 |
| gross_profit_factor | 0.6460 |
| gross_win_rate | 0.4118 |
| sharpe_ratio | -14.6392 |
| sortino_ratio | -8.5066 |
| max_drawdown | 0.9975 |
| cagr | -0.9874 |
| net_avg_win | 12.6587 |
| net_avg_loss | -25.3174 |
| avg_hold_time_bars | 2.6101 |
| exposure | 0.1986 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

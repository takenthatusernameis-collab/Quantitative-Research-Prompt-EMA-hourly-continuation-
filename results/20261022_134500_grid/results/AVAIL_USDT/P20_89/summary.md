# EMA Hourly Continuation — AVAIL/USDT P20_89

**Symbol:** AVAIL/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 451 |
| net_profit_factor | 0.4211 |
| net_win_rate | 0.3991 |
| gross_profit_factor | 0.7124 |
| gross_win_rate | 0.4146 |
| sharpe_ratio | -8.0858 |
| sortino_ratio | -3.2605 |
| max_drawdown | 0.8965 |
| cagr | -0.8031 |
| net_avg_win | 36.0440 |
| net_avg_loss | -56.8573 |
| avg_hold_time_bars | 9.8559 |
| exposure | 0.3704 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

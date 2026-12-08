# EMA Hourly Continuation — NATIX/USDT P20_34

**Symbol:** NATIX/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 573 |
| net_profit_factor | 0.2067 |
| net_win_rate | 0.3054 |
| gross_profit_factor | 0.6582 |
| gross_win_rate | 0.3316 |
| sharpe_ratio | -13.9693 |
| sortino_ratio | -6.5105 |
| max_drawdown | 0.9909 |
| cagr | -0.9676 |
| net_avg_win | 14.7565 |
| net_avg_loss | -31.3850 |
| avg_hold_time_bars | 3.5253 |
| exposure | 0.1683 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TT/USDT P89_200

**Symbol:** TT/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 631 |
| net_profit_factor | 0.2967 |
| net_win_rate | 0.2821 |
| gross_profit_factor | 0.5454 |
| gross_win_rate | 0.2884 |
| sharpe_ratio | -10.2631 |
| sortino_ratio | -3.6468 |
| max_drawdown | 0.9901 |
| cagr | -0.8377 |
| net_avg_win | 23.4592 |
| net_avg_loss | -31.0682 |
| avg_hold_time_bars | 10.4089 |
| exposure | 0.2972 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

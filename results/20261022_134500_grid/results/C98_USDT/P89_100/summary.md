# EMA Hourly Continuation — C98/USDT P89_100

**Symbol:** C98/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 338 |
| net_profit_factor | 0.3636 |
| net_win_rate | 0.4467 |
| gross_profit_factor | 0.9732 |
| gross_win_rate | 0.5030 |
| sharpe_ratio | -7.0433 |
| sortino_ratio | -2.4810 |
| max_drawdown | 0.8209 |
| cagr | -0.7132 |
| net_avg_win | 31.0040 |
| net_avg_loss | -68.8473 |
| avg_hold_time_bars | 2.8432 |
| exposure | 0.0801 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ACS/USDT P8_21

**Symbol:** ACS/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 941 |
| net_profit_factor | 0.1825 |
| net_win_rate | 0.2997 |
| gross_profit_factor | 0.5113 |
| gross_win_rate | 0.3262 |
| sharpe_ratio | -18.6726 |
| sortino_ratio | -11.0685 |
| max_drawdown | 0.9997 |
| cagr | -0.9970 |
| net_avg_win | 7.9154 |
| net_avg_loss | -18.5566 |
| avg_hold_time_bars | 3.9639 |
| exposure | 0.3083 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

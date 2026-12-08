# EMA Hourly Continuation — PONKE/USDT P8_26

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 950 |
| net_profit_factor | 0.4465 |
| net_win_rate | 0.3674 |
| gross_profit_factor | 0.7811 |
| gross_win_rate | 0.3800 |
| sharpe_ratio | -13.4779 |
| sortino_ratio | -7.9133 |
| max_drawdown | 0.9954 |
| cagr | -0.9795 |
| net_avg_win | 23.0052 |
| net_avg_loss | -29.9202 |
| avg_hold_time_bars | 3.7547 |
| exposure | 0.2948 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

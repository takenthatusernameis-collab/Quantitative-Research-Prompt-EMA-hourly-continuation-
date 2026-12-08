# EMA Hourly Continuation — MORPHO/USDT P26_100

**Symbol:** MORPHO/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 376 |
| net_profit_factor | 0.4495 |
| net_win_rate | 0.4122 |
| gross_profit_factor | 0.7362 |
| gross_win_rate | 0.4202 |
| sharpe_ratio | -6.4759 |
| sortino_ratio | -2.3793 |
| max_drawdown | 0.8039 |
| cagr | -0.6898 |
| net_avg_win | 42.0829 |
| net_avg_loss | -65.6603 |
| avg_hold_time_bars | 9.6835 |
| exposure | 0.3034 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

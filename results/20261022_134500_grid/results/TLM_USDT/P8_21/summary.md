# EMA Hourly Continuation — TLM/USDT P8_21

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 868 |
| net_profit_factor | 0.3524 |
| net_win_rate | 0.3802 |
| gross_profit_factor | 0.6924 |
| gross_win_rate | 0.4009 |
| sharpe_ratio | -12.9114 |
| sortino_ratio | -7.2660 |
| max_drawdown | 0.9935 |
| cagr | -0.9731 |
| net_avg_win | 16.3810 |
| net_avg_loss | -28.5091 |
| avg_hold_time_bars | 3.6694 |
| exposure | 0.2632 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

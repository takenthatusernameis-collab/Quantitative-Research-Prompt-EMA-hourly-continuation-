# EMA Hourly Continuation — CCD/USDT P89_100

**Symbol:** CCD/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 456 |
| net_profit_factor | 0.1587 |
| net_win_rate | 0.3421 |
| gross_profit_factor | 0.7660 |
| gross_win_rate | 0.4211 |
| sharpe_ratio | -8.3679 |
| sortino_ratio | -2.5466 |
| max_drawdown | 0.9700 |
| cagr | -0.7501 |
| net_avg_win | 11.7261 |
| net_avg_loss | -38.4220 |
| avg_hold_time_bars | 3.9825 |
| exposure | 0.0822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

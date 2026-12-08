# EMA Hourly Continuation — LYX/USDT P8_100

**Symbol:** LYX/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 531 |
| net_profit_factor | 0.5651 |
| net_win_rate | 0.4162 |
| gross_profit_factor | 0.7848 |
| gross_win_rate | 0.4237 |
| sharpe_ratio | -6.3414 |
| sortino_ratio | -2.7649 |
| max_drawdown | 0.8613 |
| cagr | -0.7353 |
| net_avg_win | 49.2815 |
| net_avg_loss | -62.1668 |
| avg_hold_time_bars | 13.8851 |
| exposure | 0.6144 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

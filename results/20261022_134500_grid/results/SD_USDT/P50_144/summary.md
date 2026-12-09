# EMA Hourly Continuation — SD/USDT P50_144

**Symbol:** SD/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.3767 |
| net_win_rate | 0.3697 |
| gross_profit_factor | 0.5767 |
| gross_win_rate | 0.3803 |
| sharpe_ratio | -6.2960 |
| sortino_ratio | -1.9978 |
| max_drawdown | 0.7595 |
| cagr | -0.6226 |
| net_avg_win | 42.5682 |
| net_avg_loss | -66.2862 |
| avg_hold_time_bars | 13.2465 |
| exposure | 0.3110 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

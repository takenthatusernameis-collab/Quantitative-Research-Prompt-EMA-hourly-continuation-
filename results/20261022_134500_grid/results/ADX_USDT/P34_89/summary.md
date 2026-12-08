# EMA Hourly Continuation — ADX/USDT P34_89

**Symbol:** ADX/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 305 |
| net_profit_factor | 0.6005 |
| net_win_rate | 0.5279 |
| gross_profit_factor | 1.2194 |
| gross_win_rate | 0.5508 |
| sharpe_ratio | -3.5620 |
| sortino_ratio | -1.1809 |
| max_drawdown | 0.5512 |
| cagr | -0.4390 |
| net_avg_win | 51.0652 |
| net_avg_loss | -95.0735 |
| avg_hold_time_bars | 8.9967 |
| exposure | 0.2287 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

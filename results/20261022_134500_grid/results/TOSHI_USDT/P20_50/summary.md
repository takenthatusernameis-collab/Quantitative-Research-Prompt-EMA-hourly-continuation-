# EMA Hourly Continuation — TOSHI/USDT P20_50

**Symbol:** TOSHI/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 570 |
| net_profit_factor | 0.4847 |
| net_win_rate | 0.4386 |
| gross_profit_factor | 0.8266 |
| gross_win_rate | 0.4491 |
| sharpe_ratio | -7.8265 |
| sortino_ratio | -3.5341 |
| max_drawdown | 0.9109 |
| cagr | -0.8251 |
| net_avg_win | 34.2457 |
| net_avg_loss | -55.1923 |
| avg_hold_time_bars | 5.3825 |
| exposure | 0.2536 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

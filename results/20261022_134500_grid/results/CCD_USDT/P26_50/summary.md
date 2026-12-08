# EMA Hourly Continuation — CCD/USDT P26_50

**Symbol:** CCD/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 749 |
| net_profit_factor | 0.2106 |
| net_win_rate | 0.3805 |
| gross_profit_factor | 0.7962 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -9.1810 |
| sortino_ratio | -3.5173 |
| max_drawdown | 0.9918 |
| cagr | -0.8510 |
| net_avg_win | 9.2849 |
| net_avg_loss | -27.0777 |
| avg_hold_time_bars | 5.1362 |
| exposure | 0.1741 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

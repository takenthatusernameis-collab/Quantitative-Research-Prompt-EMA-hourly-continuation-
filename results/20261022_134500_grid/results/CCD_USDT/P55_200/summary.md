# EMA Hourly Continuation — CCD/USDT P55_200

**Symbol:** CCD/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.4924 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7908 |
| gross_win_rate | 0.4373 |
| sharpe_ratio | -3.7797 |
| sortino_ratio | -0.9711 |
| max_drawdown | 0.7049 |
| cagr | -0.3787 |
| net_avg_win | 46.1322 |
| net_avg_loss | -70.2644 |
| avg_hold_time_bars | 19.4781 |
| exposure | 0.3023 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

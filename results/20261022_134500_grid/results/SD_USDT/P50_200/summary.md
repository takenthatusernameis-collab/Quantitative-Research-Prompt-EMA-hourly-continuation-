# EMA Hourly Continuation — SD/USDT P50_200

**Symbol:** SD/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.4699 |
| net_win_rate | 0.4096 |
| gross_profit_factor | 0.6705 |
| gross_win_rate | 0.4096 |
| sharpe_ratio | -4.6884 |
| sortino_ratio | -1.3897 |
| max_drawdown | 0.6345 |
| cagr | -0.4889 |
| net_avg_win | 52.5083 |
| net_avg_loss | -77.5368 |
| avg_hold_time_bars | 19.6345 |
| exposure | 0.4041 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

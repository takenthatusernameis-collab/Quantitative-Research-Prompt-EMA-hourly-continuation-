# EMA Hourly Continuation — LUMIA/USDT P8_20

**Symbol:** LUMIA/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 734 |
| net_profit_factor | 0.4245 |
| net_win_rate | 0.4210 |
| gross_profit_factor | 0.7888 |
| gross_win_rate | 0.4373 |
| sharpe_ratio | -9.8425 |
| sortino_ratio | -5.0659 |
| max_drawdown | 0.9695 |
| cagr | -0.9177 |
| net_avg_win | 23.1089 |
| net_avg_loss | -39.5829 |
| avg_hold_time_bars | 6.5095 |
| exposure | 0.3949 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

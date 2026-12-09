# EMA Hourly Continuation — KLV/USDT P89_200

**Symbol:** KLV/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 175 |
| net_profit_factor | 0.4585 |
| net_win_rate | 0.4114 |
| gross_profit_factor | 0.7570 |
| gross_win_rate | 0.4171 |
| sharpe_ratio | -4.3974 |
| sortino_ratio | -1.1023 |
| max_drawdown | 0.5390 |
| cagr | -0.4213 |
| net_avg_win | 61.9969 |
| net_avg_loss | -94.5283 |
| avg_hold_time_bars | 19.2114 |
| exposure | 0.2802 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

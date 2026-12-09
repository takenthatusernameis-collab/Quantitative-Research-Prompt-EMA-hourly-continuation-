# EMA Hourly Continuation — STORJ/USDT P20_21

**Symbol:** STORJ/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 700 |
| net_profit_factor | 0.1210 |
| net_win_rate | 0.2471 |
| gross_profit_factor | 0.6442 |
| gross_win_rate | 0.3457 |
| sharpe_ratio | -19.3109 |
| sortino_ratio | -10.5196 |
| max_drawdown | 0.9996 |
| cagr | -0.9965 |
| net_avg_win | 7.9562 |
| net_avg_loss | -21.5789 |
| avg_hold_time_bars | 2.2414 |
| exposure | 0.1308 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

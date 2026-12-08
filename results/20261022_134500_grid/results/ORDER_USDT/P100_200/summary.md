# EMA Hourly Continuation — ORDER/USDT P100_200

**Symbol:** ORDER/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 207 |
| net_profit_factor | 0.7791 |
| net_win_rate | 0.5314 |
| gross_profit_factor | 1.1390 |
| gross_win_rate | 0.5362 |
| sharpe_ratio | -1.3959 |
| sortino_ratio | -0.3895 |
| max_drawdown | 0.3010 |
| cagr | -0.1657 |
| net_avg_win | 70.4627 |
| net_avg_loss | -102.5592 |
| avg_hold_time_bars | 9.7150 |
| exposure | 0.1676 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

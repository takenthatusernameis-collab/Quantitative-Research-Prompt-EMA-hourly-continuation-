# EMA Hourly Continuation — STORJ/USDT P20_55

**Symbol:** STORJ/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 575 |
| net_profit_factor | 0.3836 |
| net_win_rate | 0.3896 |
| gross_profit_factor | 0.8418 |
| gross_win_rate | 0.4191 |
| sharpe_ratio | -9.8579 |
| sortino_ratio | -4.5147 |
| max_drawdown | 0.9534 |
| cagr | -0.8910 |
| net_avg_win | 26.4523 |
| net_avg_loss | -44.0026 |
| avg_hold_time_bars | 5.3704 |
| exposure | 0.2573 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

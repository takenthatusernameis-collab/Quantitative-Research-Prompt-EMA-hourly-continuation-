# EMA Hourly Continuation — ESE/USDT P12_100

**Symbol:** ESE/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 603 |
| net_profit_factor | 0.5656 |
| net_win_rate | 0.4577 |
| gross_profit_factor | 0.8208 |
| gross_win_rate | 0.4643 |
| sharpe_ratio | -4.1317 |
| sortino_ratio | -1.4203 |
| max_drawdown | 0.8474 |
| cagr | -0.4984 |
| net_avg_win | 38.8368 |
| net_avg_loss | -57.9532 |
| avg_hold_time_bars | 22.0017 |
| exposure | 0.6030 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

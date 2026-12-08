# EMA Hourly Continuation — GAS/USDT P26_200

**Symbol:** GAS/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.4974 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.8010 |
| gross_win_rate | 0.4412 |
| sharpe_ratio | -4.6723 |
| sortino_ratio | -1.3699 |
| max_drawdown | 0.6084 |
| cagr | -0.4854 |
| net_avg_win | 57.9565 |
| net_avg_loss | -87.3971 |
| avg_hold_time_bars | 27.1471 |
| exposure | 0.5384 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

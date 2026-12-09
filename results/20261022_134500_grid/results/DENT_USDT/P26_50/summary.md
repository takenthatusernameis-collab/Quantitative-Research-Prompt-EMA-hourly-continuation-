# EMA Hourly Continuation — DENT/USDT P26_50

**Symbol:** DENT/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 725 |
| net_profit_factor | 0.3517 |
| net_win_rate | 0.3283 |
| gross_profit_factor | 0.6624 |
| gross_win_rate | 0.3379 |
| sharpe_ratio | -13.2629 |
| sortino_ratio | -6.8271 |
| max_drawdown | 0.9908 |
| cagr | -0.9666 |
| net_avg_win | 22.5822 |
| net_avg_loss | -31.3750 |
| avg_hold_time_bars | 3.4690 |
| exposure | 0.2096 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

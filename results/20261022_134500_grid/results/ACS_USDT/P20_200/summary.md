# EMA Hourly Continuation — ACS/USDT P20_200

**Symbol:** ACS/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.3725 |
| net_win_rate | 0.3464 |
| gross_profit_factor | 0.5189 |
| gross_win_rate | 0.3492 |
| sharpe_ratio | -7.6576 |
| sortino_ratio | -2.7480 |
| max_drawdown | 0.8387 |
| cagr | -0.7331 |
| net_avg_win | 40.1554 |
| net_avg_loss | -57.1191 |
| avg_hold_time_bars | 19.8436 |
| exposure | 0.5872 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

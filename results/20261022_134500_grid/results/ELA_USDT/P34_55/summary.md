# EMA Hourly Continuation — ELA/USDT P34_55

**Symbol:** ELA/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 551 |
| net_profit_factor | 0.2284 |
| net_win_rate | 0.3285 |
| gross_profit_factor | 0.5892 |
| gross_win_rate | 0.3630 |
| sharpe_ratio | -12.3274 |
| sortino_ratio | -5.6035 |
| max_drawdown | 0.9794 |
| cagr | -0.9406 |
| net_avg_win | 16.0112 |
| net_avg_loss | -34.2940 |
| avg_hold_time_bars | 3.3575 |
| exposure | 0.1542 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

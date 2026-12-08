# EMA Hourly Continuation — ELA/USDT P12_50

**Symbol:** ELA/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 668 |
| net_profit_factor | 0.3604 |
| net_win_rate | 0.3862 |
| gross_profit_factor | 0.6403 |
| gross_win_rate | 0.3997 |
| sharpe_ratio | -10.1969 |
| sortino_ratio | -5.0087 |
| max_drawdown | 0.9685 |
| cagr | -0.9169 |
| net_avg_win | 21.1179 |
| net_avg_loss | -36.8717 |
| avg_hold_time_bars | 6.2575 |
| exposure | 0.3483 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

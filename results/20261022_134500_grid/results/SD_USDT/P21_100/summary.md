# EMA Hourly Continuation — SD/USDT P21_100

**Symbol:** SD/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 378 |
| net_profit_factor | 0.4374 |
| net_win_rate | 0.4021 |
| gross_profit_factor | 0.6882 |
| gross_win_rate | 0.4127 |
| sharpe_ratio | -6.3040 |
| sortino_ratio | -2.2997 |
| max_drawdown | 0.7968 |
| cagr | -0.6761 |
| net_avg_win | 40.3601 |
| net_avg_loss | -62.0651 |
| avg_hold_time_bars | 12.2725 |
| exposure | 0.3835 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

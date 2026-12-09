# EMA Hourly Continuation — TOKEN/USDT P21_100

**Symbol:** TOKEN/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.5651 |
| net_win_rate | 0.4795 |
| gross_profit_factor | 0.8951 |
| gross_win_rate | 0.4822 |
| sharpe_ratio | -4.4265 |
| sortino_ratio | -1.6043 |
| max_drawdown | 0.6569 |
| cagr | -0.5421 |
| net_avg_win | 48.7677 |
| net_avg_loss | -79.4921 |
| avg_hold_time_bars | 13.7479 |
| exposure | 0.4182 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

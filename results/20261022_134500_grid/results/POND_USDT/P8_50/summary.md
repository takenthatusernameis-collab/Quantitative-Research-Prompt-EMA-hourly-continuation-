# EMA Hourly Continuation — POND/USDT P8_50

**Symbol:** POND/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 702 |
| net_profit_factor | 0.3848 |
| net_win_rate | 0.3462 |
| gross_profit_factor | 0.6823 |
| gross_win_rate | 0.3575 |
| sharpe_ratio | -11.4685 |
| sortino_ratio | -5.7819 |
| max_drawdown | 0.9798 |
| cagr | -0.9402 |
| net_avg_win | 25.2019 |
| net_avg_loss | -34.6687 |
| avg_hold_time_bars | 7.7222 |
| exposure | 0.4517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

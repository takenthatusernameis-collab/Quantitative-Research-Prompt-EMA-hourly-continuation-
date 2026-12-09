# EMA Hourly Continuation — AVAIL/USDT P12_55

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 589 |
| net_profit_factor | 0.3521 |
| net_win_rate | 0.3922 |
| gross_profit_factor | 0.7015 |
| gross_win_rate | 0.4092 |
| sharpe_ratio | -10.3548 |
| sortino_ratio | -4.7532 |
| max_drawdown | 0.9656 |
| cagr | -0.9145 |
| net_avg_win | 22.7158 |
| net_avg_loss | -41.6288 |
| avg_hold_time_bars | 7.7861 |
| exposure | 0.3822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

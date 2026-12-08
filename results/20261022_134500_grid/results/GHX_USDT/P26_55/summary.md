# EMA Hourly Continuation — GHX/USDT P26_55

**Symbol:** GHX/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 507 |
| net_profit_factor | 0.2429 |
| net_win_rate | 0.3314 |
| gross_profit_factor | 0.5005 |
| gross_win_rate | 0.3491 |
| sharpe_ratio | -11.8667 |
| sortino_ratio | -5.1668 |
| max_drawdown | 0.9725 |
| cagr | -0.9271 |
| net_avg_win | 18.5674 |
| net_avg_loss | -37.8840 |
| avg_hold_time_bars | 4.9250 |
| exposure | 0.2081 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

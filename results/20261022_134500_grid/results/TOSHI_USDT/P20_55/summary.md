# EMA Hourly Continuation — TOSHI/USDT P20_55

**Symbol:** TOSHI/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 537 |
| net_profit_factor | 0.5309 |
| net_win_rate | 0.4451 |
| gross_profit_factor | 0.8923 |
| gross_win_rate | 0.4600 |
| sharpe_ratio | -6.9090 |
| sortino_ratio | -3.0330 |
| max_drawdown | 0.8698 |
| cagr | -0.7714 |
| net_avg_win | 41.1925 |
| net_avg_loss | -62.2238 |
| avg_hold_time_bars | 6.2737 |
| exposure | 0.2785 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

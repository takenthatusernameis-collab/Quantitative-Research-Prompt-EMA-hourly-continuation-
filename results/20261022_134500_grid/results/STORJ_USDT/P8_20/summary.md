# EMA Hourly Continuation — STORJ/USDT P8_20

**Symbol:** STORJ/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 923 |
| net_profit_factor | 0.3168 |
| net_win_rate | 0.3694 |
| gross_profit_factor | 0.8546 |
| gross_win_rate | 0.4160 |
| sharpe_ratio | -14.7661 |
| sortino_ratio | -8.6483 |
| max_drawdown | 0.9975 |
| cagr | -0.9871 |
| net_avg_win | 13.5649 |
| net_avg_loss | -25.0854 |
| avg_hold_time_bars | 3.3835 |
| exposure | 0.2602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

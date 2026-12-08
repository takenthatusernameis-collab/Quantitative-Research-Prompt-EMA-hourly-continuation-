# EMA Hourly Continuation — WOD/USDT P20_21

**Symbol:** WOD/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 578 |
| net_profit_factor | 0.0718 |
| net_win_rate | 0.2751 |
| gross_profit_factor | 0.5390 |
| gross_win_rate | 0.3218 |
| sharpe_ratio | -17.1940 |
| sortino_ratio | -8.4679 |
| max_drawdown | 0.9990 |
| cagr | -0.9933 |
| net_avg_win | 4.8567 |
| net_avg_loss | -25.6844 |
| avg_hold_time_bars | 2.0865 |
| exposure | 0.1005 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

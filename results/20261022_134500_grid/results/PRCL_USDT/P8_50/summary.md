# EMA Hourly Continuation — PRCL/USDT P8_50

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 744 |
| net_profit_factor | 0.4898 |
| net_win_rate | 0.4046 |
| gross_profit_factor | 0.7578 |
| gross_win_rate | 0.4247 |
| sharpe_ratio | -8.9757 |
| sortino_ratio | -4.6323 |
| max_drawdown | 0.9565 |
| cagr | -0.8916 |
| net_avg_win | 30.4079 |
| net_avg_loss | -42.1848 |
| avg_hold_time_bars | 6.6989 |
| exposure | 0.4119 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

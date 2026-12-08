# EMA Hourly Continuation — KAIA/USDT P26_50

**Symbol:** KAIA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 511 |
| net_profit_factor | 0.3698 |
| net_win_rate | 0.4247 |
| gross_profit_factor | 0.9910 |
| gross_win_rate | 0.4677 |
| sharpe_ratio | -9.4662 |
| sortino_ratio | -4.0793 |
| max_drawdown | 0.9479 |
| cagr | -0.8768 |
| net_avg_win | 25.5379 |
| net_avg_loss | -50.9766 |
| avg_hold_time_bars | 4.5793 |
| exposure | 0.1934 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

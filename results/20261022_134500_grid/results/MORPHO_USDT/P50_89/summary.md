# EMA Hourly Continuation — MORPHO/USDT P50_89

**Symbol:** MORPHO/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.3651 |
| net_win_rate | 0.3964 |
| gross_profit_factor | 0.7114 |
| gross_win_rate | 0.4093 |
| sharpe_ratio | -8.1281 |
| sortino_ratio | -3.0473 |
| max_drawdown | 0.8828 |
| cagr | -0.7858 |
| net_avg_win | 33.0248 |
| net_avg_loss | -59.4030 |
| avg_hold_time_bars | 5.0052 |
| exposure | 0.1610 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

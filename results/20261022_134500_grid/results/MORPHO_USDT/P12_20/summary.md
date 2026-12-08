# EMA Hourly Continuation — MORPHO/USDT P12_20

**Symbol:** MORPHO/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 819 |
| net_profit_factor | 0.2878 |
| net_win_rate | 0.3895 |
| gross_profit_factor | 0.7177 |
| gross_win_rate | 0.4310 |
| sharpe_ratio | -14.1732 |
| sortino_ratio | -7.8581 |
| max_drawdown | 0.9961 |
| cagr | -0.9824 |
| net_avg_win | 12.6160 |
| net_avg_loss | -27.9698 |
| avg_hold_time_bars | 2.2637 |
| exposure | 0.1545 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

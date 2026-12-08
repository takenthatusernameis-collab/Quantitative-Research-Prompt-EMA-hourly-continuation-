# EMA Hourly Continuation — LUMIA/USDT P20_26

**Symbol:** LUMIA/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 602 |
| net_profit_factor | 0.2308 |
| net_win_rate | 0.3638 |
| gross_profit_factor | 0.5725 |
| gross_win_rate | 0.3937 |
| sharpe_ratio | -12.3930 |
| sortino_ratio | -5.8826 |
| max_drawdown | 0.9840 |
| cagr | -0.9500 |
| net_avg_win | 13.4785 |
| net_avg_loss | -33.3994 |
| avg_hold_time_bars | 5.8571 |
| exposure | 0.2914 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

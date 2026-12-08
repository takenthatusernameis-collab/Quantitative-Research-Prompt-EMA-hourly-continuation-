# EMA Hourly Continuation — BANANA/USDT P12_20

**Symbol:** BANANA/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 762 |
| net_profit_factor | 0.3006 |
| net_win_rate | 0.3963 |
| gross_profit_factor | 0.7340 |
| gross_win_rate | 0.4409 |
| sharpe_ratio | -13.3190 |
| sortino_ratio | -7.0937 |
| max_drawdown | 0.9938 |
| cagr | -0.9747 |
| net_avg_win | 14.1396 |
| net_avg_loss | -30.8863 |
| avg_hold_time_bars | 3.0643 |
| exposure | 0.1930 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

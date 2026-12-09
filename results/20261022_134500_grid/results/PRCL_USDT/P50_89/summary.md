# EMA Hourly Continuation — PRCL/USDT P50_89

**Symbol:** PRCL/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 463 |
| net_profit_factor | 0.4925 |
| net_win_rate | 0.4341 |
| gross_profit_factor | 0.8654 |
| gross_win_rate | 0.4514 |
| sharpe_ratio | -7.2134 |
| sortino_ratio | -2.9489 |
| max_drawdown | 0.8687 |
| cagr | -0.7643 |
| net_avg_win | 41.7204 |
| net_avg_loss | -64.9883 |
| avg_hold_time_bars | 4.3715 |
| exposure | 0.1673 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

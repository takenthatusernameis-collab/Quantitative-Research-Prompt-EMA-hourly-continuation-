# EMA Hourly Continuation — ALEPH/USDT P55_89

**Symbol:** ALEPH/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.3942 |
| net_win_rate | 0.4349 |
| gross_profit_factor | 0.8479 |
| gross_win_rate | 0.4730 |
| sharpe_ratio | -6.3559 |
| sortino_ratio | -2.1553 |
| max_drawdown | 0.7698 |
| cagr | -0.6554 |
| net_avg_win | 36.4517 |
| net_avg_loss | -71.1796 |
| avg_hold_time_bars | 6.0857 |
| exposure | 0.1598 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

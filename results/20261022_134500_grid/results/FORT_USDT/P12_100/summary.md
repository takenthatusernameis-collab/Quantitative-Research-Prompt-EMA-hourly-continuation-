# EMA Hourly Continuation — FORT/USDT P12_100

**Symbol:** FORT/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.4904 |
| net_win_rate | 0.4227 |
| gross_profit_factor | 0.7453 |
| gross_win_rate | 0.4250 |
| sharpe_ratio | -5.9021 |
| sortino_ratio | -2.3405 |
| max_drawdown | 0.7870 |
| cagr | -0.6715 |
| net_avg_win | 40.6188 |
| net_avg_loss | -60.6521 |
| avg_hold_time_bars | 12.9091 |
| exposure | 0.4695 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PRCL/USDT P12_89

**Symbol:** PRCL/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 535 |
| net_profit_factor | 0.5325 |
| net_win_rate | 0.4150 |
| gross_profit_factor | 0.7848 |
| gross_win_rate | 0.4243 |
| sharpe_ratio | -6.9312 |
| sortino_ratio | -3.0311 |
| max_drawdown | 0.8726 |
| cagr | -0.7692 |
| net_avg_win | 44.5272 |
| net_avg_loss | -59.3127 |
| avg_hold_time_bars | 10.4355 |
| exposure | 0.4614 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — HEART/USDT P34_144

**Symbol:** HEART/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 387 |
| net_profit_factor | 0.5673 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.7834 |
| gross_win_rate | 0.4496 |
| sharpe_ratio | -3.2388 |
| sortino_ratio | -0.8907 |
| max_drawdown | 0.6776 |
| cagr | -0.3495 |
| net_avg_win | 50.3321 |
| net_avg_loss | -70.9804 |
| avg_hold_time_bars | 20.6460 |
| exposure | 0.3632 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — VERONA/USDT P12_55

**Symbol:** VERONA/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.4015 |
| net_win_rate | 0.3868 |
| gross_profit_factor | 0.7137 |
| gross_win_rate | 0.4176 |
| sharpe_ratio | -8.0719 |
| sortino_ratio | -3.2724 |
| max_drawdown | 0.8918 |
| cagr | -0.8011 |
| net_avg_win | 33.9388 |
| net_avg_loss | -53.3291 |
| avg_hold_time_bars | 8.2549 |
| exposure | 0.3130 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GODS/USDT P34_89

**Symbol:** GODS/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.5304 |
| net_win_rate | 0.4771 |
| gross_profit_factor | 0.9970 |
| gross_win_rate | 0.5033 |
| sharpe_ratio | -4.4596 |
| sortino_ratio | -1.4735 |
| max_drawdown | 0.6429 |
| cagr | -0.5177 |
| net_avg_win | 48.8584 |
| net_avg_loss | -84.0632 |
| avg_hold_time_bars | 9.4967 |
| exposure | 0.2422 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

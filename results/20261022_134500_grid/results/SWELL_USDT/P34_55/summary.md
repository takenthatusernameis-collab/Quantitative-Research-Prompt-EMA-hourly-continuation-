# EMA Hourly Continuation — SWELL/USDT P34_55

**Symbol:** SWELL/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 504 |
| net_profit_factor | 0.3765 |
| net_win_rate | 0.3810 |
| gross_profit_factor | 0.7295 |
| gross_win_rate | 0.4067 |
| sharpe_ratio | -9.6515 |
| sortino_ratio | -4.1646 |
| max_drawdown | 0.9431 |
| cagr | -0.8713 |
| net_avg_win | 29.5502 |
| net_avg_loss | -48.3031 |
| avg_hold_time_bars | 3.8968 |
| exposure | 0.1637 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

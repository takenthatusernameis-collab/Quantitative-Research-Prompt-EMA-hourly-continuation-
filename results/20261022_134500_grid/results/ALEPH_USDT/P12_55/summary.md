# EMA Hourly Continuation — ALEPH/USDT P12_55

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 452 |
| net_profit_factor | 0.4069 |
| net_win_rate | 0.4071 |
| gross_profit_factor | 0.6751 |
| gross_win_rate | 0.4181 |
| sharpe_ratio | -7.6624 |
| sortino_ratio | -3.0866 |
| max_drawdown | 0.8819 |
| cagr | -0.7820 |
| net_avg_win | 32.6585 |
| net_avg_loss | -55.1045 |
| avg_hold_time_bars | 8.8341 |
| exposure | 0.3327 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DRIFT/USDT P89_144

**Symbol:** DRIFT/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 263 |
| net_profit_factor | 0.5302 |
| net_win_rate | 0.4525 |
| gross_profit_factor | 0.8515 |
| gross_win_rate | 0.4601 |
| sharpe_ratio | -4.3762 |
| sortino_ratio | -1.3608 |
| max_drawdown | 0.6156 |
| cagr | -0.4755 |
| net_avg_win | 55.6685 |
| net_avg_loss | -86.7600 |
| avg_hold_time_bars | 6.6996 |
| exposure | 0.1468 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

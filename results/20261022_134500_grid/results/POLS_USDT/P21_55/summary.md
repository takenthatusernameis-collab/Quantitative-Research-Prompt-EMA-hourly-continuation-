# EMA Hourly Continuation — POLS/USDT P21_55

**Symbol:** POLS/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 623 |
| net_profit_factor | 0.3420 |
| net_win_rate | 0.3130 |
| gross_profit_factor | 0.6170 |
| gross_win_rate | 0.3274 |
| sharpe_ratio | -12.7383 |
| sortino_ratio | -6.1036 |
| max_drawdown | 0.9844 |
| cagr | -0.9496 |
| net_avg_win | 26.2033 |
| net_avg_loss | -34.9124 |
| avg_hold_time_bars | 6.2135 |
| exposure | 0.3226 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — POND/USDT P12_26

**Symbol:** POND/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 810 |
| net_profit_factor | 0.3429 |
| net_win_rate | 0.3383 |
| gross_profit_factor | 0.8369 |
| gross_win_rate | 0.3593 |
| sharpe_ratio | -14.5654 |
| sortino_ratio | -7.9670 |
| max_drawdown | 0.9961 |
| cagr | -0.9821 |
| net_avg_win | 18.9705 |
| net_avg_loss | -28.2786 |
| avg_hold_time_bars | 3.4222 |
| exposure | 0.2310 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — HMSTR/USDT P8_34

**Symbol:** HMSTR/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 717 |
| net_profit_factor | 0.4170 |
| net_win_rate | 0.4240 |
| gross_profit_factor | 0.7703 |
| gross_win_rate | 0.4324 |
| sharpe_ratio | -9.9403 |
| sortino_ratio | -5.0680 |
| max_drawdown | 0.9699 |
| cagr | -0.9207 |
| net_avg_win | 22.7933 |
| net_avg_loss | -40.2380 |
| avg_hold_time_bars | 6.6304 |
| exposure | 0.3962 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

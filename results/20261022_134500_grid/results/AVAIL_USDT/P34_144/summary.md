# EMA Hourly Continuation — AVAIL/USDT P34_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.4083 |
| net_win_rate | 0.3926 |
| gross_profit_factor | 0.6085 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -5.3748 |
| sortino_ratio | -1.6774 |
| max_drawdown | 0.6871 |
| cagr | -0.5502 |
| net_avg_win | 43.3090 |
| net_avg_loss | -68.5545 |
| avg_hold_time_bars | 19.5185 |
| exposure | 0.4392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

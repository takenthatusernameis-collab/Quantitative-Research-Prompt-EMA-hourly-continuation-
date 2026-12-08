# EMA Hourly Continuation — GIGA/USDT P89_200

**Symbol:** GIGA/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 210 |
| net_profit_factor | 0.6318 |
| net_win_rate | 0.4571 |
| gross_profit_factor | 0.8730 |
| gross_win_rate | 0.4571 |
| sharpe_ratio | -2.9362 |
| sortino_ratio | -0.8137 |
| max_drawdown | 0.4488 |
| cagr | -0.3151 |
| net_avg_win | 72.7450 |
| net_avg_loss | -96.9642 |
| avg_hold_time_bars | 12.8286 |
| exposure | 0.2227 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

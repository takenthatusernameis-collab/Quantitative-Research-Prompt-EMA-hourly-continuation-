# EMA Hourly Continuation — NATIX/USDT P34_144

**Symbol:** NATIX/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 103 |
| net_profit_factor | 0.5258 |
| net_win_rate | 0.4369 |
| gross_profit_factor | 0.7795 |
| gross_win_rate | 0.4369 |
| sharpe_ratio | -2.6290 |
| sortino_ratio | -0.4968 |
| max_drawdown | 0.3141 |
| cagr | -0.2227 |
| net_avg_win | 71.9028 |
| net_avg_loss | -106.1012 |
| avg_hold_time_bars | 73.9903 |
| exposure | 0.6351 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

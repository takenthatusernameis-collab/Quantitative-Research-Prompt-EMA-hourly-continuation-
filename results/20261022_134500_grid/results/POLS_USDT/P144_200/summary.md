# EMA Hourly Continuation — POLS/USDT P144_200

**Symbol:** POLS/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 368 |
| net_profit_factor | 0.2474 |
| net_win_rate | 0.2799 |
| gross_profit_factor | 0.4273 |
| gross_win_rate | 0.2908 |
| sharpe_ratio | -10.8204 |
| sortino_ratio | -4.0734 |
| max_drawdown | 0.9361 |
| cagr | -0.8610 |
| net_avg_win | 29.7725 |
| net_avg_loss | -46.7790 |
| avg_hold_time_bars | 4.8505 |
| exposure | 0.1487 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — NAVX/USDT P55_89

**Symbol:** NAVX/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 402 |
| net_profit_factor | 0.2528 |
| net_win_rate | 0.3284 |
| gross_profit_factor | 0.4631 |
| gross_win_rate | 0.3358 |
| sharpe_ratio | -10.1401 |
| sortino_ratio | -3.9174 |
| max_drawdown | 0.9306 |
| cagr | -0.8554 |
| net_avg_win | 23.8129 |
| net_avg_loss | -46.0597 |
| avg_hold_time_bars | 4.5697 |
| exposure | 0.1531 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

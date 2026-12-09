# EMA Hourly Continuation — WILD/USDT P8_55

**Symbol:** WILD/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 472 |
| net_profit_factor | 0.5119 |
| net_win_rate | 0.4004 |
| gross_profit_factor | 0.7607 |
| gross_win_rate | 0.4025 |
| sharpe_ratio | -6.8764 |
| sortino_ratio | -2.8268 |
| max_drawdown | 0.8496 |
| cagr | -0.7423 |
| net_avg_win | 46.8340 |
| net_avg_loss | -61.0980 |
| avg_hold_time_bars | 14.3326 |
| exposure | 0.5637 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

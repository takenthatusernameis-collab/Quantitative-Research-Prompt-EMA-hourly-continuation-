# EMA Hourly Continuation — HEART/USDT P8_21

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1326 |
| net_profit_factor | 0.3966 |
| net_win_rate | 0.4012 |
| gross_profit_factor | 0.8228 |
| gross_win_rate | 0.4223 |
| sharpe_ratio | -11.5499 |
| sortino_ratio | -5.9328 |
| max_drawdown | 0.9995 |
| cagr | -0.9531 |
| net_avg_win | 12.3498 |
| net_avg_loss | -20.8633 |
| avg_hold_time_bars | 4.0807 |
| exposure | 0.2460 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

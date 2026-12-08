# EMA Hourly Continuation — WOD/USDT P12_55

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 496 |
| net_profit_factor | 0.4469 |
| net_win_rate | 0.4214 |
| gross_profit_factor | 0.8556 |
| gross_win_rate | 0.4476 |
| sharpe_ratio | -6.9270 |
| sortino_ratio | -2.9165 |
| max_drawdown | 0.8647 |
| cagr | -0.7633 |
| net_avg_win | 33.2911 |
| net_avg_loss | -54.2459 |
| avg_hold_time_bars | 9.7903 |
| exposure | 0.4047 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

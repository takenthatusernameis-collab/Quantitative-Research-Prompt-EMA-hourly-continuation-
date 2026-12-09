# EMA Hourly Continuation — TOKEN/USDT P8_55

**Symbol:** TOKEN/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 572 |
| net_profit_factor | 0.4956 |
| net_win_rate | 0.4510 |
| gross_profit_factor | 0.8298 |
| gross_win_rate | 0.4580 |
| sharpe_ratio | -6.9393 |
| sortino_ratio | -3.1724 |
| max_drawdown | 0.8789 |
| cagr | -0.7837 |
| net_avg_win | 33.4099 |
| net_avg_loss | -55.3866 |
| avg_hold_time_bars | 10.5017 |
| exposure | 0.5006 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

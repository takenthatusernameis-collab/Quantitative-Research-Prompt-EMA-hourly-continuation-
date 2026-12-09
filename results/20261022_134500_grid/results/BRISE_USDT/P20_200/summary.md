# EMA Hourly Continuation — BRISE/USDT P20_200

**Symbol:** BRISE/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 276 |
| net_profit_factor | 0.4660 |
| net_win_rate | 0.3768 |
| gross_profit_factor | 0.6319 |
| gross_win_rate | 0.3804 |
| sharpe_ratio | -5.3820 |
| sortino_ratio | -1.7098 |
| max_drawdown | 0.6757 |
| cagr | -0.5504 |
| net_avg_win | 55.8337 |
| net_avg_loss | -72.4479 |
| avg_hold_time_bars | 27.9493 |
| exposure | 0.6428 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

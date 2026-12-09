# EMA Hourly Continuation — AVAIL/USDT P8_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 149 |
| net_profit_factor | 0.6048 |
| net_win_rate | 0.4430 |
| gross_profit_factor | 0.8250 |
| gross_win_rate | 0.4564 |
| sharpe_ratio | -2.5205 |
| sortino_ratio | -0.5880 |
| max_drawdown | 0.4323 |
| cagr | -0.2399 |
| net_avg_win | 72.6267 |
| net_avg_loss | -95.4838 |
| avg_hold_time_bars | 68.2886 |
| exposure | 0.8479 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

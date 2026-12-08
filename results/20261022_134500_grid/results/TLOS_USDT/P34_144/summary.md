# EMA Hourly Continuation — TLOS/USDT P34_144

**Symbol:** TLOS/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 201 |
| net_profit_factor | 0.5310 |
| net_win_rate | 0.4726 |
| gross_profit_factor | 0.9362 |
| gross_win_rate | 0.4826 |
| sharpe_ratio | -3.7970 |
| sortino_ratio | -1.0137 |
| max_drawdown | 0.5330 |
| cagr | -0.4015 |
| net_avg_win | 60.1869 |
| net_avg_loss | -101.5786 |
| avg_hold_time_bars | 21.9403 |
| exposure | 0.3675 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

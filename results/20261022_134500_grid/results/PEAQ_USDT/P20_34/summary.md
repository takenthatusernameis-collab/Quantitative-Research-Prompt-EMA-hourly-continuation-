# EMA Hourly Continuation — PEAQ/USDT P20_34

**Symbol:** PEAQ/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 570 |
| net_profit_factor | 0.4164 |
| net_win_rate | 0.4404 |
| gross_profit_factor | 0.7688 |
| gross_win_rate | 0.4526 |
| sharpe_ratio | -8.1862 |
| sortino_ratio | -3.7149 |
| max_drawdown | 0.9237 |
| cagr | -0.8452 |
| net_avg_win | 26.2152 |
| net_avg_loss | -49.5397 |
| avg_hold_time_bars | 3.5351 |
| exposure | 0.1679 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

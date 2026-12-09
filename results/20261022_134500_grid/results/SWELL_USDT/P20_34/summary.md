# EMA Hourly Continuation — SWELL/USDT P20_34

**Symbol:** SWELL/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 606 |
| net_profit_factor | 0.4097 |
| net_win_rate | 0.3845 |
| gross_profit_factor | 0.8111 |
| gross_win_rate | 0.4026 |
| sharpe_ratio | -10.7985 |
| sortino_ratio | -5.1223 |
| max_drawdown | 0.9691 |
| cagr | -0.9197 |
| net_avg_win | 28.8442 |
| net_avg_loss | -43.9797 |
| avg_hold_time_bars | 3.5264 |
| exposure | 0.1781 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

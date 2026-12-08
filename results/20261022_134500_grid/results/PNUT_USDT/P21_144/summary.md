# EMA Hourly Continuation — PNUT/USDT P21_144

**Symbol:** PNUT/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 289 |
| net_profit_factor | 0.5899 |
| net_win_rate | 0.4394 |
| gross_profit_factor | 0.8427 |
| gross_win_rate | 0.4498 |
| sharpe_ratio | -4.0272 |
| sortino_ratio | -1.3097 |
| max_drawdown | 0.5881 |
| cagr | -0.4546 |
| net_avg_win | 64.2422 |
| net_avg_loss | -85.3692 |
| avg_hold_time_bars | 21.5190 |
| exposure | 0.5140 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

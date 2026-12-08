# EMA Hourly Continuation — TLOS/USDT P26_89

**Symbol:** TLOS/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 274 |
| net_profit_factor | 0.4885 |
| net_win_rate | 0.4562 |
| gross_profit_factor | 0.9082 |
| gross_win_rate | 0.4708 |
| sharpe_ratio | -5.1064 |
| sortino_ratio | -1.6016 |
| max_drawdown | 0.6798 |
| cagr | -0.5514 |
| net_avg_win | 50.9176 |
| net_avg_loss | -87.4431 |
| avg_hold_time_bars | 13.0876 |
| exposure | 0.2988 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

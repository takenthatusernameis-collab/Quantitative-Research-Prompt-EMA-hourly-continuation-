# EMA Hourly Continuation — HMSTR/USDT P20_21

**Symbol:** HMSTR/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 721 |
| net_profit_factor | 0.1125 |
| net_win_rate | 0.2621 |
| gross_profit_factor | 0.4399 |
| gross_win_rate | 0.3010 |
| sharpe_ratio | -20.4697 |
| sortino_ratio | -11.5483 |
| max_drawdown | 0.9999 |
| cagr | -0.9986 |
| net_avg_win | 6.7084 |
| net_avg_loss | -21.1780 |
| avg_hold_time_bars | 1.6824 |
| exposure | 0.1011 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

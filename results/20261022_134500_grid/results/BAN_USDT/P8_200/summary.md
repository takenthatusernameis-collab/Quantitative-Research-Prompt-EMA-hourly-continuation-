# EMA Hourly Continuation — BAN/USDT P8_200

**Symbol:** BAN/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.4053 |
| net_win_rate | 0.3823 |
| gross_profit_factor | 0.6318 |
| gross_win_rate | 0.3857 |
| sharpe_ratio | -6.4305 |
| sortino_ratio | -2.0951 |
| max_drawdown | 0.7606 |
| cagr | -0.6341 |
| net_avg_win | 45.5006 |
| net_avg_loss | -69.4647 |
| avg_hold_time_bars | 28.5939 |
| exposure | 0.6982 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

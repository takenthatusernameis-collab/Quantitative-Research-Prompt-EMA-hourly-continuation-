# EMA Hourly Continuation — STORJ/USDT P34_100

**Symbol:** STORJ/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.4102 |
| net_win_rate | 0.3974 |
| gross_profit_factor | 0.7624 |
| gross_win_rate | 0.4130 |
| sharpe_ratio | -7.1090 |
| sortino_ratio | -2.6708 |
| max_drawdown | 0.8274 |
| cagr | -0.7175 |
| net_avg_win | 37.4106 |
| net_avg_loss | -60.1443 |
| avg_hold_time_bars | 10.0753 |
| exposure | 0.3232 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

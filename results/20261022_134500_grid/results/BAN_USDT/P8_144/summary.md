# EMA Hourly Continuation — BAN/USDT P8_144

**Symbol:** BAN/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.4674 |
| net_win_rate | 0.3947 |
| gross_profit_factor | 0.7773 |
| gross_win_rate | 0.4263 |
| sharpe_ratio | -6.8155 |
| sortino_ratio | -2.5050 |
| max_drawdown | 0.8268 |
| cagr | -0.7105 |
| net_avg_win | 47.7961 |
| net_avg_loss | -66.6919 |
| avg_hold_time_bars | 19.7447 |
| exposure | 0.6252 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

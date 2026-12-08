# EMA Hourly Continuation — LRC/USDT P26_34

**Symbol:** LRC/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 717 |
| net_profit_factor | 0.2162 |
| net_win_rate | 0.3305 |
| gross_profit_factor | 0.7189 |
| gross_win_rate | 0.3961 |
| sharpe_ratio | -15.8947 |
| sortino_ratio | -8.4041 |
| max_drawdown | 0.9978 |
| cagr | -0.9885 |
| net_avg_win | 11.6130 |
| net_avg_loss | -26.5213 |
| avg_hold_time_bars | 2.3054 |
| exposure | 0.1378 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

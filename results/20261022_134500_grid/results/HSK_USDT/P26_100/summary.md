# EMA Hourly Continuation — HSK/USDT P26_100

**Symbol:** HSK/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.3484 |
| net_win_rate | 0.3971 |
| gross_profit_factor | 0.6769 |
| gross_win_rate | 0.4200 |
| sharpe_ratio | -7.7284 |
| sortino_ratio | -2.7249 |
| max_drawdown | 0.8559 |
| cagr | -0.7522 |
| net_avg_win | 32.8600 |
| net_avg_loss | -62.1375 |
| avg_hold_time_bars | 11.6771 |
| exposure | 0.3379 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

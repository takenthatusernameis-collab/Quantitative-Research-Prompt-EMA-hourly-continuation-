# EMA Hourly Continuation — HSK/USDT P21_100

**Symbol:** HSK/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 363 |
| net_profit_factor | 0.3928 |
| net_win_rate | 0.4050 |
| gross_profit_factor | 0.7678 |
| gross_win_rate | 0.4408 |
| sharpe_ratio | -7.2848 |
| sortino_ratio | -2.6171 |
| max_drawdown | 0.8439 |
| cagr | -0.7324 |
| net_avg_win | 36.8768 |
| net_avg_loss | -63.8953 |
| avg_hold_time_bars | 13.5317 |
| exposure | 0.4061 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

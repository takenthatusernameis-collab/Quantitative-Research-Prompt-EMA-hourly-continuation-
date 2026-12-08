# EMA Hourly Continuation — HSK/USDT P21_50

**Symbol:** HSK/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.3453 |
| net_win_rate | 0.3670 |
| gross_profit_factor | 0.7510 |
| gross_win_rate | 0.4176 |
| sharpe_ratio | -10.7122 |
| sortino_ratio | -4.3874 |
| max_drawdown | 0.9624 |
| cagr | -0.9026 |
| net_avg_win | 30.3185 |
| net_avg_loss | -50.9102 |
| avg_hold_time_bars | 7.2813 |
| exposure | 0.2739 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

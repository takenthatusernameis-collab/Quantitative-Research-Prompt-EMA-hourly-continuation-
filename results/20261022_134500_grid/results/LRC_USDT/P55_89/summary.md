# EMA Hourly Continuation — LRC/USDT P55_89

**Symbol:** LRC/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 459 |
| net_profit_factor | 0.3821 |
| net_win_rate | 0.4052 |
| gross_profit_factor | 0.7706 |
| gross_win_rate | 0.4183 |
| sharpe_ratio | -8.6931 |
| sortino_ratio | -3.5913 |
| max_drawdown | 0.9110 |
| cagr | -0.8280 |
| net_avg_win | 30.2629 |
| net_avg_loss | -53.9626 |
| avg_hold_time_bars | 4.3137 |
| exposure | 0.1650 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

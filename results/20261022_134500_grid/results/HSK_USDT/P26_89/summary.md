# EMA Hourly Continuation — HSK/USDT P26_89

**Symbol:** HSK/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 367 |
| net_profit_factor | 0.3710 |
| net_win_rate | 0.4033 |
| gross_profit_factor | 0.7371 |
| gross_win_rate | 0.4251 |
| sharpe_ratio | -7.9945 |
| sortino_ratio | -2.8979 |
| max_drawdown | 0.8756 |
| cagr | -0.7731 |
| net_avg_win | 34.7101 |
| net_avg_loss | -63.2287 |
| avg_hold_time_bars | 10.4741 |
| exposure | 0.3178 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

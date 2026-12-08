# EMA Hourly Continuation — DYM/USDT P21_144

**Symbol:** DYM/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.6649 |
| net_win_rate | 0.4830 |
| gross_profit_factor | 0.9422 |
| gross_win_rate | 0.4830 |
| sharpe_ratio | -2.8531 |
| sortino_ratio | -0.8848 |
| max_drawdown | 0.4576 |
| cagr | -0.3448 |
| net_avg_win | 68.1377 |
| net_avg_loss | -95.7504 |
| avg_hold_time_bars | 23.9925 |
| exposure | 0.5298 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

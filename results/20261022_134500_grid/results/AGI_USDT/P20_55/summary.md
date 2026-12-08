# EMA Hourly Continuation — AGI/USDT P20_55

**Symbol:** AGI/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.4483 |
| net_win_rate | 0.4216 |
| gross_profit_factor | 0.7491 |
| gross_win_rate | 0.4265 |
| sharpe_ratio | -6.3482 |
| sortino_ratio | -2.4453 |
| max_drawdown | 0.8003 |
| cagr | -0.6911 |
| net_avg_win | 37.7930 |
| net_avg_loss | -61.4406 |
| avg_hold_time_bars | 9.1225 |
| exposure | 0.3102 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

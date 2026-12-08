# EMA Hourly Continuation — MAV/USDT P55_89

**Symbol:** MAV/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.4387 |
| net_win_rate | 0.4290 |
| gross_profit_factor | 0.7885 |
| gross_win_rate | 0.4448 |
| sharpe_ratio | -5.8831 |
| sortino_ratio | -2.0041 |
| max_drawdown | 0.7327 |
| cagr | -0.6147 |
| net_avg_win | 42.0704 |
| net_avg_loss | -72.0576 |
| avg_hold_time_bars | 7.2965 |
| exposure | 0.1912 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

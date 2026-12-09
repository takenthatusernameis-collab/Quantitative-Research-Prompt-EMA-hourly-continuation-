# EMA Hourly Continuation — SCR/USDT P20_100

**Symbol:** SCR/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 382 |
| net_profit_factor | 0.6461 |
| net_win_rate | 0.4791 |
| gross_profit_factor | 0.9547 |
| gross_win_rate | 0.4869 |
| sharpe_ratio | -3.6896 |
| sortino_ratio | -1.3907 |
| max_drawdown | 0.6084 |
| cagr | -0.4756 |
| net_avg_win | 58.5666 |
| net_avg_loss | -83.3520 |
| avg_hold_time_bars | 12.7461 |
| exposure | 0.4057 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

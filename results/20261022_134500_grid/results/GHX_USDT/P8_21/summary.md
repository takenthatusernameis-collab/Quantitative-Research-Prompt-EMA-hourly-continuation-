# EMA Hourly Continuation — GHX/USDT P8_21

**Symbol:** GHX/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 831 |
| net_profit_factor | 0.2038 |
| net_win_rate | 0.3093 |
| gross_profit_factor | 0.4888 |
| gross_win_rate | 0.3502 |
| sharpe_ratio | -16.9869 |
| sortino_ratio | -9.4909 |
| max_drawdown | 0.9990 |
| cagr | -0.9936 |
| net_avg_win | 9.9485 |
| net_avg_loss | -21.8587 |
| avg_hold_time_bars | 3.7268 |
| exposure | 0.2581 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TT/USDT P21_34

**Symbol:** TT/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1352 |
| net_profit_factor | 0.1966 |
| net_win_rate | 0.2544 |
| gross_profit_factor | 0.5641 |
| gross_win_rate | 0.2892 |
| sharpe_ratio | -17.6598 |
| sortino_ratio | -9.4091 |
| max_drawdown | 1.0000 |
| cagr | -0.9914 |
| net_avg_win | 7.1145 |
| net_avg_loss | -12.3486 |
| avg_hold_time_bars | 3.8499 |
| exposure | 0.2355 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

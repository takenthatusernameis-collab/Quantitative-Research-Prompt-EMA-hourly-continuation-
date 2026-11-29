# EMA Hourly Continuation — TT/USDT P21_26

**Symbol:** TT/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1411 |
| net_profit_factor | 0.1006 |
| net_win_rate | 0.2282 |
| gross_profit_factor | 0.4208 |
| gross_win_rate | 0.2672 |
| sharpe_ratio | -20.0805 |
| sortino_ratio | -11.0914 |
| max_drawdown | 1.0000 |
| cagr | -0.9972 |
| net_avg_win | 3.4730 |
| net_avg_loss | -10.2096 |
| avg_hold_time_bars | 3.2310 |
| exposure | 0.2063 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

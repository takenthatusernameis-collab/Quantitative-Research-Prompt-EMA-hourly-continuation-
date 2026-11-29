# EMA Hourly Continuation — TT/USDT P89_100

**Symbol:** TT/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 871 |
| net_profit_factor | 0.1464 |
| net_win_rate | 0.2216 |
| gross_profit_factor | 0.4883 |
| gross_win_rate | 0.2664 |
| sharpe_ratio | -15.3110 |
| sortino_ratio | -6.6571 |
| max_drawdown | 0.9998 |
| cagr | -0.9694 |
| net_avg_win | 8.8874 |
| net_avg_loss | -17.2769 |
| avg_hold_time_bars | 4.1148 |
| exposure | 0.1622 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

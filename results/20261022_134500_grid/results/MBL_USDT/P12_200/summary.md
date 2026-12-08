# EMA Hourly Continuation — MBL/USDT P12_200

**Symbol:** MBL/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.3509 |
| net_win_rate | 0.3713 |
| gross_profit_factor | 0.5939 |
| gross_win_rate | 0.3772 |
| sharpe_ratio | -7.5849 |
| sortino_ratio | -2.6293 |
| max_drawdown | 0.8460 |
| cagr | -0.7390 |
| net_avg_win | 35.9082 |
| net_avg_loss | -60.4470 |
| avg_hold_time_bars | 23.5819 |
| exposure | 0.6666 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

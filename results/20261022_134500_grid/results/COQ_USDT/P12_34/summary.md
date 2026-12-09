# EMA Hourly Continuation — COQ/USDT P12_34

**Symbol:** COQ/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 817 |
| net_profit_factor | 0.4464 |
| net_win_rate | 0.3415 |
| gross_profit_factor | 0.7212 |
| gross_win_rate | 0.3427 |
| sharpe_ratio | -13.0097 |
| sortino_ratio | -7.1268 |
| max_drawdown | 0.9916 |
| cagr | -0.9694 |
| net_avg_win | 28.6632 |
| net_avg_loss | -33.2950 |
| avg_hold_time_bars | 3.8800 |
| exposure | 0.2642 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

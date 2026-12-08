# EMA Hourly Continuation — PEAQ/USDT P12_50

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 591 |
| net_profit_factor | 0.5889 |
| net_win_rate | 0.4687 |
| gross_profit_factor | 0.8964 |
| gross_win_rate | 0.4788 |
| sharpe_ratio | -5.3782 |
| sortino_ratio | -2.4909 |
| max_drawdown | 0.8270 |
| cagr | -0.6956 |
| net_avg_win | 41.5732 |
| net_avg_loss | -62.2776 |
| avg_hold_time_bars | 7.2217 |
| exposure | 0.3557 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

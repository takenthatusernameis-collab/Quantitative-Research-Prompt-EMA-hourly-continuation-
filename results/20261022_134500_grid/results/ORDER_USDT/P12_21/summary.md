# EMA Hourly Continuation — ORDER/USDT P12_21

**Symbol:** ORDER/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 720 |
| net_profit_factor | 0.3645 |
| net_win_rate | 0.4069 |
| gross_profit_factor | 0.7657 |
| gross_win_rate | 0.4528 |
| sharpe_ratio | -11.2650 |
| sortino_ratio | -5.8298 |
| max_drawdown | 0.9818 |
| cagr | -0.9454 |
| net_avg_win | 19.2093 |
| net_avg_loss | -36.1640 |
| avg_hold_time_bars | 3.0500 |
| exposure | 0.1830 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ACS/USDT P21_144

**Symbol:** ACS/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 417 |
| net_profit_factor | 0.3823 |
| net_win_rate | 0.3549 |
| gross_profit_factor | 0.5567 |
| gross_win_rate | 0.3669 |
| sharpe_ratio | -8.1837 |
| sortino_ratio | -3.1723 |
| max_drawdown | 0.8773 |
| cagr | -0.7810 |
| net_avg_win | 36.6819 |
| net_avg_loss | -52.7934 |
| avg_hold_time_bars | 15.2710 |
| exposure | 0.5263 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

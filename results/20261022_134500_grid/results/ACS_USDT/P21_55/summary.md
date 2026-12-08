# EMA Hourly Continuation — ACS/USDT P21_55

**Symbol:** ACS/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 623 |
| net_profit_factor | 0.2502 |
| net_win_rate | 0.3210 |
| gross_profit_factor | 0.4881 |
| gross_win_rate | 0.3371 |
| sharpe_ratio | -13.1866 |
| sortino_ratio | -6.2980 |
| max_drawdown | 0.9881 |
| cagr | -0.9588 |
| net_avg_win | 16.4807 |
| net_avg_loss | -31.1444 |
| avg_hold_time_bars | 6.4141 |
| exposure | 0.3303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

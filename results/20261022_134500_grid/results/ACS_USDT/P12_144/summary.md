# EMA Hourly Continuation — ACS/USDT P12_144

**Symbol:** ACS/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 451 |
| net_profit_factor | 0.3765 |
| net_win_rate | 0.3481 |
| gross_profit_factor | 0.5451 |
| gross_win_rate | 0.3592 |
| sharpe_ratio | -8.7295 |
| sortino_ratio | -3.5019 |
| max_drawdown | 0.9036 |
| cagr | -0.8162 |
| net_avg_win | 34.7616 |
| net_avg_loss | -49.2980 |
| avg_hold_time_bars | 16.1951 |
| exposure | 0.6037 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — KRL/USDT P50_55

**Symbol:** KRL/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.0859 |
| net_win_rate | 0.1732 |
| gross_profit_factor | 0.7545 |
| gross_win_rate | 0.3723 |
| sharpe_ratio | -13.2007 |
| sortino_ratio | -4.8658 |
| max_drawdown | 0.9752 |
| cagr | -0.9327 |
| net_avg_win | 22.9053 |
| net_avg_loss | -55.8548 |
| avg_hold_time_bars | 6.0866 |
| exposure | 0.1172 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

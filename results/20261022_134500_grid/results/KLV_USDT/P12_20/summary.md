# EMA Hourly Continuation — KLV/USDT P12_20

**Symbol:** KLV/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 777 |
| net_profit_factor | 0.1967 |
| net_win_rate | 0.2909 |
| gross_profit_factor | 0.5778 |
| gross_win_rate | 0.3385 |
| sharpe_ratio | -18.9321 |
| sortino_ratio | -10.6954 |
| max_drawdown | 0.9996 |
| cagr | -0.9970 |
| net_avg_win | 10.8301 |
| net_avg_loss | -22.5844 |
| avg_hold_time_bars | 2.7091 |
| exposure | 0.1754 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — KLV/USDT P12_26

**Symbol:** KLV/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 723 |
| net_profit_factor | 0.2523 |
| net_win_rate | 0.3320 |
| gross_profit_factor | 0.6084 |
| gross_win_rate | 0.3624 |
| sharpe_ratio | -15.7982 |
| sortino_ratio | -8.3182 |
| max_drawdown | 0.9978 |
| cagr | -0.9886 |
| net_avg_win | 14.0293 |
| net_avg_loss | -27.6299 |
| avg_hold_time_bars | 3.6418 |
| exposure | 0.2194 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

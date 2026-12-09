# EMA Hourly Continuation — KLV/USDT P21_34

**Symbol:** KLV/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 604 |
| net_profit_factor | 0.2256 |
| net_win_rate | 0.3328 |
| gross_profit_factor | 0.6235 |
| gross_win_rate | 0.3758 |
| sharpe_ratio | -14.7538 |
| sortino_ratio | -7.2007 |
| max_drawdown | 0.9951 |
| cagr | -0.9791 |
| net_avg_win | 14.4189 |
| net_avg_loss | -31.8815 |
| avg_hold_time_bars | 3.0513 |
| exposure | 0.1536 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

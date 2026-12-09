# EMA Hourly Continuation — KLV/USDT P21_89

**Symbol:** KLV/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.4011 |
| net_win_rate | 0.4253 |
| gross_profit_factor | 0.7376 |
| gross_win_rate | 0.4383 |
| sharpe_ratio | -6.0063 |
| sortino_ratio | -1.9922 |
| max_drawdown | 0.7634 |
| cagr | -0.6333 |
| net_avg_win | 38.1921 |
| net_avg_loss | -70.4644 |
| avg_hold_time_bars | 18.4351 |
| exposure | 0.4732 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

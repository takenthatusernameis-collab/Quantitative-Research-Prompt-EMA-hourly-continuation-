# EMA Hourly Continuation — BAN/USDT P20_89

**Symbol:** BAN/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.4597 |
| net_win_rate | 0.4224 |
| gross_profit_factor | 0.8097 |
| gross_win_rate | 0.4504 |
| sharpe_ratio | -6.4712 |
| sortino_ratio | -2.4152 |
| max_drawdown | 0.8171 |
| cagr | -0.6979 |
| net_avg_win | 41.3150 |
| net_avg_loss | -65.7160 |
| avg_hold_time_bars | 13.1527 |
| exposure | 0.4308 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

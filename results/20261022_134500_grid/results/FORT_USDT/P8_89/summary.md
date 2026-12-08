# EMA Hourly Continuation — FORT/USDT P8_89

**Symbol:** FORT/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 472 |
| net_profit_factor | 0.4082 |
| net_win_rate | 0.3877 |
| gross_profit_factor | 0.6633 |
| gross_win_rate | 0.3983 |
| sharpe_ratio | -7.4157 |
| sortino_ratio | -3.0303 |
| max_drawdown | 0.8722 |
| cagr | -0.7701 |
| net_avg_win | 32.7422 |
| net_avg_loss | -50.7904 |
| avg_hold_time_bars | 12.9174 |
| exposure | 0.5040 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

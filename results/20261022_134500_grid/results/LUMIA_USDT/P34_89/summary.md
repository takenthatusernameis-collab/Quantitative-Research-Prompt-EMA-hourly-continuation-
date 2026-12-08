# EMA Hourly Continuation — LUMIA/USDT P34_89

**Symbol:** LUMIA/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.5816 |
| net_win_rate | 0.4759 |
| gross_profit_factor | 0.8906 |
| gross_win_rate | 0.4791 |
| sharpe_ratio | -3.6110 |
| sortino_ratio | -1.2072 |
| max_drawdown | 0.5778 |
| cagr | -0.4400 |
| net_avg_win | 51.7521 |
| net_avg_loss | -80.7913 |
| avg_hold_time_bars | 16.6302 |
| exposure | 0.4275 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

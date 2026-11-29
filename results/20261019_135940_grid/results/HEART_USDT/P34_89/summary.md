# EMA Hourly Continuation — HEART/USDT P34_89

**Symbol:** HEART/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 504 |
| net_profit_factor | 0.5312 |
| net_win_rate | 0.4484 |
| gross_profit_factor | 0.8115 |
| gross_win_rate | 0.4484 |
| sharpe_ratio | -4.4710 |
| sortino_ratio | -1.4031 |
| max_drawdown | 0.8401 |
| cagr | -0.4991 |
| net_avg_win | 41.2956 |
| net_avg_loss | -63.2046 |
| avg_hold_time_bars | 9.8095 |
| exposure | 0.2247 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

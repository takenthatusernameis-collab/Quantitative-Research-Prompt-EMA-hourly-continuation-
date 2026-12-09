# EMA Hourly Continuation — BRISE/USDT P34_89

**Symbol:** BRISE/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 513 |
| net_profit_factor | 0.3471 |
| net_win_rate | 0.3158 |
| gross_profit_factor | 0.5464 |
| gross_win_rate | 0.3158 |
| sharpe_ratio | -10.8614 |
| sortino_ratio | -4.7638 |
| max_drawdown | 0.9557 |
| cagr | -0.8940 |
| net_avg_win | 31.2983 |
| net_avg_loss | -41.6176 |
| avg_hold_time_bars | 5.4016 |
| exposure | 0.2309 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

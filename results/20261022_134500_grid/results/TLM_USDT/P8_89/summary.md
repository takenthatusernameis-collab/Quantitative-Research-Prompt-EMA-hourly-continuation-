# EMA Hourly Continuation — TLM/USDT P8_89

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 486 |
| net_profit_factor | 0.4719 |
| net_win_rate | 0.4115 |
| gross_profit_factor | 0.7318 |
| gross_win_rate | 0.4280 |
| sharpe_ratio | -6.6795 |
| sortino_ratio | -2.7885 |
| max_drawdown | 0.8464 |
| cagr | -0.7375 |
| net_avg_win | 37.6352 |
| net_avg_loss | -55.7707 |
| avg_hold_time_bars | 13.9465 |
| exposure | 0.5602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

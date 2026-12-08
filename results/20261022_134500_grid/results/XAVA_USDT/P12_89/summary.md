# EMA Hourly Continuation — XAVA/USDT P12_89

**Symbol:** XAVA/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.3147 |
| net_win_rate | 0.3965 |
| gross_profit_factor | 0.7007 |
| gross_win_rate | 0.4257 |
| sharpe_ratio | -7.7486 |
| sortino_ratio | -2.7362 |
| max_drawdown | 0.8717 |
| cagr | -0.7604 |
| net_avg_win | 28.9951 |
| net_avg_loss | -60.5333 |
| avg_hold_time_bars | 19.5394 |
| exposure | 0.5585 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

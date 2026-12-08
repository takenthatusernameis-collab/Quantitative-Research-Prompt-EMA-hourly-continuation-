# EMA Hourly Continuation — VERONA/USDT P50_89

**Symbol:** VERONA/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.4014 |
| net_win_rate | 0.4265 |
| gross_profit_factor | 0.7389 |
| gross_win_rate | 0.4409 |
| sharpe_ratio | -5.6636 |
| sortino_ratio | -1.8079 |
| max_drawdown | 0.7098 |
| cagr | -0.5868 |
| net_avg_win | 39.5608 |
| net_avg_loss | -73.2961 |
| avg_hold_time_bars | 6.5269 |
| exposure | 0.1517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

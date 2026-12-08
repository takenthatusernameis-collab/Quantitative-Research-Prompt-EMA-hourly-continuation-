# EMA Hourly Continuation — BANANA/USDT P55_89

**Symbol:** BANANA/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.5550 |
| net_win_rate | 0.4661 |
| gross_profit_factor | 1.0297 |
| gross_win_rate | 0.4896 |
| sharpe_ratio | -5.4488 |
| sortino_ratio | -2.0501 |
| max_drawdown | 0.7449 |
| cagr | -0.6225 |
| net_avg_win | 51.5187 |
| net_avg_loss | -81.0592 |
| avg_hold_time_bars | 4.7656 |
| exposure | 0.1513 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — NATIX/USDT P8_89

**Symbol:** NATIX/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.4957 |
| net_win_rate | 0.4209 |
| gross_profit_factor | 0.7457 |
| gross_win_rate | 0.4251 |
| sharpe_ratio | -6.1140 |
| sortino_ratio | -2.5541 |
| max_drawdown | 0.8253 |
| cagr | -0.7086 |
| net_avg_win | 39.0849 |
| net_avg_loss | -57.3242 |
| avg_hold_time_bars | 13.3183 |
| exposure | 0.5405 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

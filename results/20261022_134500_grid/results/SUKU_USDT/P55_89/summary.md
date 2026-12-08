# EMA Hourly Continuation — SUKU/USDT P55_89

**Symbol:** SUKU/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 637 |
| net_profit_factor | 0.3892 |
| net_win_rate | 0.3893 |
| gross_profit_factor | 0.8089 |
| gross_win_rate | 0.4160 |
| sharpe_ratio | -7.8776 |
| sortino_ratio | -2.8177 |
| max_drawdown | 0.9711 |
| cagr | -0.7537 |
| net_avg_win | 24.9307 |
| net_avg_loss | -40.8394 |
| avg_hold_time_bars | 6.3140 |
| exposure | 0.1828 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

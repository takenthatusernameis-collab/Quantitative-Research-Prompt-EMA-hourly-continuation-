# EMA Hourly Continuation — LMWR/USDT P12_89

**Symbol:** LMWR/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 503 |
| net_profit_factor | 0.4431 |
| net_win_rate | 0.4274 |
| gross_profit_factor | 0.7650 |
| gross_win_rate | 0.4453 |
| sharpe_ratio | -6.7751 |
| sortino_ratio | -2.9011 |
| max_drawdown | 0.8583 |
| cagr | -0.7476 |
| net_avg_win | 31.3950 |
| net_avg_loss | -52.8918 |
| avg_hold_time_bars | 12.1372 |
| exposure | 0.5088 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

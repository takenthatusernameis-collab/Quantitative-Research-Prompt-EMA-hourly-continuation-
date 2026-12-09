# EMA Hourly Continuation — KLV/USDT P50_89

**Symbol:** KLV/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.3125 |
| net_win_rate | 0.3919 |
| gross_profit_factor | 0.6434 |
| gross_win_rate | 0.3953 |
| sharpe_ratio | -7.6261 |
| sortino_ratio | -2.5186 |
| max_drawdown | 0.8403 |
| cagr | -0.7246 |
| net_avg_win | 32.4856 |
| net_avg_loss | -66.9914 |
| avg_hold_time_bars | 10.1486 |
| exposure | 0.2503 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

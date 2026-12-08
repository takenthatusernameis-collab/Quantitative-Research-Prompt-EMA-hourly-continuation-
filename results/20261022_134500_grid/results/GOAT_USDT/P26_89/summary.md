# EMA Hourly Continuation — GOAT/USDT P26_89

**Symbol:** GOAT/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.4925 |
| net_win_rate | 0.4385 |
| gross_profit_factor | 0.7886 |
| gross_win_rate | 0.4487 |
| sharpe_ratio | -5.6314 |
| sortino_ratio | -2.0922 |
| max_drawdown | 0.7587 |
| cagr | -0.6397 |
| net_avg_win | 42.8872 |
| net_avg_loss | -68.0012 |
| avg_hold_time_bars | 10.9282 |
| exposure | 0.3523 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

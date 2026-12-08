# EMA Hourly Continuation — GOAT/USDT P12_89

**Symbol:** GOAT/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 387 |
| net_profit_factor | 0.6252 |
| net_win_rate | 0.4961 |
| gross_profit_factor | 0.9363 |
| gross_win_rate | 0.4961 |
| sharpe_ratio | -3.3693 |
| sortino_ratio | -1.2645 |
| max_drawdown | 0.6147 |
| cagr | -0.4491 |
| net_avg_win | 48.7427 |
| net_avg_loss | -76.7657 |
| avg_hold_time_bars | 17.6796 |
| exposure | 0.5655 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

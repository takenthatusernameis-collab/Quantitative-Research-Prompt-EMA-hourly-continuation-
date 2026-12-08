# EMA Hourly Continuation — COW/USDT P26_89

**Symbol:** COW/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.5503 |
| net_win_rate | 0.4415 |
| gross_profit_factor | 0.8691 |
| gross_win_rate | 0.4532 |
| sharpe_ratio | -4.9041 |
| sortino_ratio | -1.7283 |
| max_drawdown | 0.6853 |
| cagr | -0.5607 |
| net_avg_win | 55.0131 |
| net_avg_loss | -79.0323 |
| avg_hold_time_bars | 11.9678 |
| exposure | 0.3383 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

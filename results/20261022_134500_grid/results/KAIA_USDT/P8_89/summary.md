# EMA Hourly Continuation — KAIA/USDT P8_89

**Symbol:** KAIA/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 425 |
| net_profit_factor | 0.5020 |
| net_win_rate | 0.4494 |
| gross_profit_factor | 0.9328 |
| gross_win_rate | 0.4729 |
| sharpe_ratio | -6.0538 |
| sortino_ratio | -2.3693 |
| max_drawdown | 0.8056 |
| cagr | -0.6862 |
| net_avg_win | 42.1271 |
| net_avg_loss | -68.4976 |
| avg_hold_time_bars | 17.6400 |
| exposure | 0.6196 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

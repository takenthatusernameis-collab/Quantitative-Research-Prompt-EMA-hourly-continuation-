# EMA Hourly Continuation — VIRTUAL/USDT P55_89

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 369 |
| net_profit_factor | 0.4501 |
| net_win_rate | 0.4336 |
| gross_profit_factor | 0.7949 |
| gross_win_rate | 0.4472 |
| sharpe_ratio | -6.1764 |
| sortino_ratio | -2.2386 |
| max_drawdown | 0.7941 |
| cagr | -0.6699 |
| net_avg_win | 40.0853 |
| net_avg_loss | -68.1799 |
| avg_hold_time_bars | 4.1680 |
| exposure | 0.1271 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

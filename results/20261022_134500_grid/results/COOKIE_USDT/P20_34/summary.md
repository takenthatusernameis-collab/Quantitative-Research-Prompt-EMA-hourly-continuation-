# EMA Hourly Continuation — COOKIE/USDT P20_34

**Symbol:** COOKIE/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 597 |
| net_profit_factor | 0.4008 |
| net_win_rate | 0.4121 |
| gross_profit_factor | 0.8370 |
| gross_win_rate | 0.4472 |
| sharpe_ratio | -9.6936 |
| sortino_ratio | -4.5199 |
| max_drawdown | 0.9562 |
| cagr | -0.8958 |
| net_avg_win | 25.9621 |
| net_avg_loss | -45.3994 |
| avg_hold_time_bars | 3.2613 |
| exposure | 0.1623 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

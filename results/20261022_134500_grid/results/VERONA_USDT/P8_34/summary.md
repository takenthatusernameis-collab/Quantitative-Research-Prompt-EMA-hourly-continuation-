# EMA Hourly Continuation — VERONA/USDT P8_34

**Symbol:** VERONA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 551 |
| net_profit_factor | 0.4497 |
| net_win_rate | 0.4156 |
| gross_profit_factor | 0.7925 |
| gross_win_rate | 0.4392 |
| sharpe_ratio | -8.3013 |
| sortino_ratio | -3.7177 |
| max_drawdown | 0.9190 |
| cagr | -0.8368 |
| net_avg_win | 32.7078 |
| net_avg_loss | -51.7241 |
| avg_hold_time_bars | 7.1652 |
| exposure | 0.3290 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

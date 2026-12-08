# EMA Hourly Continuation — BANANA/USDT P89_100

**Symbol:** BANANA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 346 |
| net_profit_factor | 0.3445 |
| net_win_rate | 0.4017 |
| gross_profit_factor | 0.9001 |
| gross_win_rate | 0.4595 |
| sharpe_ratio | -8.3761 |
| sortino_ratio | -3.0373 |
| max_drawdown | 0.8791 |
| cagr | -0.7820 |
| net_avg_win | 33.1971 |
| net_avg_loss | -64.7054 |
| avg_hold_time_bars | 3.1214 |
| exposure | 0.0893 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

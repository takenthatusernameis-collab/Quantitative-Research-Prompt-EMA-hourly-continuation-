# EMA Hourly Continuation — BANANA/USDT P12_55

**Symbol:** BANANA/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 503 |
| net_profit_factor | 0.5247 |
| net_win_rate | 0.4553 |
| gross_profit_factor | 0.9048 |
| gross_win_rate | 0.4732 |
| sharpe_ratio | -6.2440 |
| sortino_ratio | -2.6520 |
| max_drawdown | 0.8355 |
| cagr | -0.7258 |
| net_avg_win | 40.1379 |
| net_avg_loss | -63.9287 |
| avg_hold_time_bars | 10.4592 |
| exposure | 0.4349 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — KAIA/USDT P12_100

**Symbol:** KAIA/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 354 |
| net_profit_factor | 0.4448 |
| net_win_rate | 0.4294 |
| gross_profit_factor | 0.8310 |
| gross_win_rate | 0.4520 |
| sharpe_ratio | -6.0081 |
| sortino_ratio | -2.1321 |
| max_drawdown | 0.7729 |
| cagr | -0.6520 |
| net_avg_win | 40.4455 |
| net_avg_loss | -68.4175 |
| avg_hold_time_bars | 20.3983 |
| exposure | 0.5968 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

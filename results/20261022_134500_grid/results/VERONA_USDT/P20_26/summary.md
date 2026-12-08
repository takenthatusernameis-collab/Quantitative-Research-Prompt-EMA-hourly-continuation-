# EMA Hourly Continuation — VERONA/USDT P20_26

**Symbol:** VERONA/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.2881 |
| net_win_rate | 0.3426 |
| gross_profit_factor | 0.7463 |
| gross_win_rate | 0.4043 |
| sharpe_ratio | -11.9535 |
| sortino_ratio | -5.1200 |
| max_drawdown | 0.9760 |
| cagr | -0.9324 |
| net_avg_win | 24.5065 |
| net_avg_loss | -44.3230 |
| avg_hold_time_bars | 3.1574 |
| exposure | 0.1237 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

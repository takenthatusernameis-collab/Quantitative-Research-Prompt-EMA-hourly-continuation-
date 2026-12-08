# EMA Hourly Continuation — PEAQ/USDT P12_26

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 710 |
| net_profit_factor | 0.4686 |
| net_win_rate | 0.4394 |
| gross_profit_factor | 0.8107 |
| gross_win_rate | 0.4549 |
| sharpe_ratio | -8.7649 |
| sortino_ratio | -4.4523 |
| max_drawdown | 0.9534 |
| cagr | -0.8870 |
| net_avg_win | 26.8382 |
| net_avg_loss | -44.8972 |
| avg_hold_time_bars | 3.6085 |
| exposure | 0.2135 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

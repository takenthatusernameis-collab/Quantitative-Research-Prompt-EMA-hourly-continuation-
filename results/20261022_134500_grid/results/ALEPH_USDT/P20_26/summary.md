# EMA Hourly Continuation — ALEPH/USDT P20_26

**Symbol:** ALEPH/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 480 |
| net_profit_factor | 0.2019 |
| net_win_rate | 0.3312 |
| gross_profit_factor | 0.6242 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -12.9076 |
| sortino_ratio | -5.5852 |
| max_drawdown | 0.9845 |
| cagr | -0.9517 |
| net_avg_win | 15.6613 |
| net_avg_loss | -38.4196 |
| avg_hold_time_bars | 3.2583 |
| exposure | 0.1303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

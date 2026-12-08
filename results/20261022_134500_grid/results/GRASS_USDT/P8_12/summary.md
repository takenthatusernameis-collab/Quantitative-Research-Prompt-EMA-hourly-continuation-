# EMA Hourly Continuation — GRASS/USDT P8_12

**Symbol:** GRASS/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1021 |
| net_profit_factor | 0.2738 |
| net_win_rate | 0.3800 |
| gross_profit_factor | 0.7148 |
| gross_win_rate | 0.4172 |
| sharpe_ratio | -15.1747 |
| sortino_ratio | -9.3163 |
| max_drawdown | 0.9986 |
| cagr | -0.9916 |
| net_avg_win | 9.7022 |
| net_avg_loss | -21.7223 |
| avg_hold_time_bars | 1.8325 |
| exposure | 0.1559 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

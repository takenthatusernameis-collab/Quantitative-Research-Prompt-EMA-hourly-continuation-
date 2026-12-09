# EMA Hourly Continuation — AVAIL/USDT P21_34

**Symbol:** AVAIL/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 602 |
| net_profit_factor | 0.2574 |
| net_win_rate | 0.3654 |
| gross_profit_factor | 0.7038 |
| gross_win_rate | 0.4186 |
| sharpe_ratio | -13.0500 |
| sortino_ratio | -6.2547 |
| max_drawdown | 0.9884 |
| cagr | -0.9613 |
| net_avg_win | 15.5699 |
| net_avg_loss | -34.8407 |
| avg_hold_time_bars | 3.8920 |
| exposure | 0.1953 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

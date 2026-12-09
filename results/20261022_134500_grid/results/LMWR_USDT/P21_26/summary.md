# EMA Hourly Continuation — LMWR/USDT P21_26

**Symbol:** LMWR/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 721 |
| net_profit_factor | 0.1721 |
| net_win_rate | 0.2968 |
| gross_profit_factor | 0.5656 |
| gross_win_rate | 0.3620 |
| sharpe_ratio | -17.5199 |
| sortino_ratio | -9.3972 |
| max_drawdown | 0.9992 |
| cagr | -0.9943 |
| net_avg_win | 9.7043 |
| net_avg_loss | -23.8032 |
| avg_hold_time_bars | 2.7171 |
| exposure | 0.1633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

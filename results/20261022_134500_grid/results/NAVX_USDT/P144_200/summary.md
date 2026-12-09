# EMA Hourly Continuation — NAVX/USDT P144_200

**Symbol:** NAVX/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.3111 |
| net_win_rate | 0.3345 |
| gross_profit_factor | 0.6166 |
| gross_win_rate | 0.3592 |
| sharpe_ratio | -8.3860 |
| sortino_ratio | -2.7102 |
| max_drawdown | 0.8558 |
| cagr | -0.7527 |
| net_avg_win | 40.5234 |
| net_avg_loss | -65.4742 |
| avg_hold_time_bars | 5.2183 |
| exposure | 0.1235 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

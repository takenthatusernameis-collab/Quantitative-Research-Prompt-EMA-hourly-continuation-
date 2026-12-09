# EMA Hourly Continuation — NAVX/USDT P34_50

**Symbol:** NAVX/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 529 |
| net_profit_factor | 0.2467 |
| net_win_rate | 0.3346 |
| gross_profit_factor | 0.5093 |
| gross_win_rate | 0.3573 |
| sharpe_ratio | -11.8442 |
| sortino_ratio | -5.3265 |
| max_drawdown | 0.9735 |
| cagr | -0.9272 |
| net_avg_win | 17.9882 |
| net_avg_loss | -36.6692 |
| avg_hold_time_bars | 3.4140 |
| exposure | 0.1505 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

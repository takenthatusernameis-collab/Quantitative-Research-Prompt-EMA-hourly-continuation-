# EMA Hourly Continuation — BRISE/USDT P144_200

**Symbol:** BRISE/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.2083 |
| net_win_rate | 0.2415 |
| gross_profit_factor | 0.3334 |
| gross_win_rate | 0.2453 |
| sharpe_ratio | -9.7894 |
| sortino_ratio | -3.1213 |
| max_drawdown | 0.8690 |
| cagr | -0.7718 |
| net_avg_win | 35.6739 |
| net_avg_loss | -54.5372 |
| avg_hold_time_bars | 3.5132 |
| exposure | 0.0776 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

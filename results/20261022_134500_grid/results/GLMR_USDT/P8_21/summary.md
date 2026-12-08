# EMA Hourly Continuation — GLMR/USDT P8_21

**Symbol:** GLMR/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 947 |
| net_profit_factor | 0.3107 |
| net_win_rate | 0.3738 |
| gross_profit_factor | 0.8071 |
| gross_win_rate | 0.3981 |
| sharpe_ratio | -14.5707 |
| sortino_ratio | -8.5917 |
| max_drawdown | 0.9976 |
| cagr | -0.9872 |
| net_avg_win | 12.6997 |
| net_avg_loss | -24.4015 |
| avg_hold_time_bars | 3.3527 |
| exposure | 0.2646 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

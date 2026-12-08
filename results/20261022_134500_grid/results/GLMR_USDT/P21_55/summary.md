# EMA Hourly Continuation — GLMR/USDT P21_55

**Symbol:** GLMR/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 630 |
| net_profit_factor | 0.4074 |
| net_win_rate | 0.4032 |
| gross_profit_factor | 0.7577 |
| gross_win_rate | 0.4175 |
| sharpe_ratio | -9.3254 |
| sortino_ratio | -4.4746 |
| max_drawdown | 0.9509 |
| cagr | -0.8862 |
| net_avg_win | 25.6838 |
| net_avg_loss | -42.5915 |
| avg_hold_time_bars | 4.6810 |
| exposure | 0.2457 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

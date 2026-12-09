# EMA Hourly Continuation — NAVX/USDT P21_55

**Symbol:** NAVX/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.3709 |
| net_win_rate | 0.3828 |
| gross_profit_factor | 0.6282 |
| gross_win_rate | 0.3948 |
| sharpe_ratio | -8.7971 |
| sortino_ratio | -3.7555 |
| max_drawdown | 0.9238 |
| cagr | -0.8412 |
| net_avg_win | 28.3803 |
| net_avg_loss | -47.4566 |
| avg_hold_time_bars | 6.5691 |
| exposure | 0.2732 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

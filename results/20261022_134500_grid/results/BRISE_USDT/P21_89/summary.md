# EMA Hourly Continuation — BRISE/USDT P21_89

**Symbol:** BRISE/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 558 |
| net_profit_factor | 0.4159 |
| net_win_rate | 0.3566 |
| gross_profit_factor | 0.6298 |
| gross_win_rate | 0.3566 |
| sharpe_ratio | -9.5016 |
| sortino_ratio | -4.3233 |
| max_drawdown | 0.9404 |
| cagr | -0.8683 |
| net_avg_win | 33.5544 |
| net_avg_loss | -44.7220 |
| avg_hold_time_bars | 7.7043 |
| exposure | 0.3583 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

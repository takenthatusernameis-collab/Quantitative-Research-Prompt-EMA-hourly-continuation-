# EMA Hourly Continuation — SPA/USDT P12_34

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 562 |
| net_profit_factor | 0.2826 |
| net_win_rate | 0.3256 |
| gross_profit_factor | 0.6064 |
| gross_win_rate | 0.3505 |
| sharpe_ratio | -12.4496 |
| sortino_ratio | -5.7093 |
| max_drawdown | 0.9818 |
| cagr | -0.9441 |
| net_avg_win | 21.1153 |
| net_avg_loss | -36.0732 |
| avg_hold_time_bars | 5.4520 |
| exposure | 0.2553 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

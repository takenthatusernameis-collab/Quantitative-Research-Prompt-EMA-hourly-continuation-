# EMA Hourly Continuation — FORT/USDT P20_100

**Symbol:** FORT/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 407 |
| net_profit_factor | 0.4909 |
| net_win_rate | 0.4152 |
| gross_profit_factor | 0.7540 |
| gross_win_rate | 0.4226 |
| sharpe_ratio | -5.9379 |
| sortino_ratio | -2.2812 |
| max_drawdown | 0.7720 |
| cagr | -0.6566 |
| net_avg_win | 44.0134 |
| net_avg_loss | -63.6647 |
| avg_hold_time_bars | 11.0541 |
| exposure | 0.3719 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

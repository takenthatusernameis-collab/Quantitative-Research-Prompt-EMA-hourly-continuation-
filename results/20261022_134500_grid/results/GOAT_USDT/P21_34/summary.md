# EMA Hourly Continuation — GOAT/USDT P21_34

**Symbol:** GOAT/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 663 |
| net_profit_factor | 0.3148 |
| net_win_rate | 0.4012 |
| gross_profit_factor | 0.6725 |
| gross_win_rate | 0.4238 |
| sharpe_ratio | -11.5980 |
| sortino_ratio | -5.6938 |
| max_drawdown | 0.9835 |
| cagr | -0.9475 |
| net_avg_win | 16.9786 |
| net_avg_loss | -36.1344 |
| avg_hold_time_bars | 2.7225 |
| exposure | 0.1492 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

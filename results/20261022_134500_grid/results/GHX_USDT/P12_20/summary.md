# EMA Hourly Continuation — GHX/USDT P12_20

**Symbol:** GHX/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 741 |
| net_profit_factor | 0.1543 |
| net_win_rate | 0.2726 |
| gross_profit_factor | 0.4467 |
| gross_win_rate | 0.3293 |
| sharpe_ratio | -18.0222 |
| sortino_ratio | -9.7554 |
| max_drawdown | 0.9992 |
| cagr | -0.9947 |
| net_avg_win | 9.0264 |
| net_avg_loss | -21.9216 |
| avg_hold_time_bars | 3.1903 |
| exposure | 0.1970 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

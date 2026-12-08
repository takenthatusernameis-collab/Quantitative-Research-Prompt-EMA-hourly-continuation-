# EMA Hourly Continuation — PONKE/USDT P12_26

**Symbol:** PONKE/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 871 |
| net_profit_factor | 0.4238 |
| net_win_rate | 0.3662 |
| gross_profit_factor | 0.7973 |
| gross_win_rate | 0.3835 |
| sharpe_ratio | -13.4938 |
| sortino_ratio | -7.6119 |
| max_drawdown | 0.9945 |
| cagr | -0.9768 |
| net_avg_win | 22.9257 |
| net_avg_loss | -31.2642 |
| avg_hold_time_bars | 3.1607 |
| exposure | 0.2276 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

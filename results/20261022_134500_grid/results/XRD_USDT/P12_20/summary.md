# EMA Hourly Continuation — XRD/USDT P12_20

**Symbol:** XRD/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 766 |
| net_profit_factor | 0.2114 |
| net_win_rate | 0.3198 |
| gross_profit_factor | 0.5026 |
| gross_win_rate | 0.3564 |
| sharpe_ratio | -15.9362 |
| sortino_ratio | -8.5759 |
| max_drawdown | 0.9979 |
| cagr | -0.9887 |
| net_avg_win | 10.9178 |
| net_avg_loss | -24.2867 |
| avg_hold_time_bars | 3.8303 |
| exposure | 0.2445 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

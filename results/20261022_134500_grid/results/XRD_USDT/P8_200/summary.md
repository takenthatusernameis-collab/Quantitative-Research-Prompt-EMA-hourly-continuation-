# EMA Hourly Continuation — XRD/USDT P8_200

**Symbol:** XRD/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.4400 |
| net_win_rate | 0.3798 |
| gross_profit_factor | 0.6192 |
| gross_win_rate | 0.3846 |
| sharpe_ratio | -4.6762 |
| sortino_ratio | -1.2656 |
| max_drawdown | 0.6174 |
| cagr | -0.4623 |
| net_avg_win | 56.9430 |
| net_avg_loss | -79.2548 |
| avg_hold_time_bars | 45.4423 |
| exposure | 0.7877 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

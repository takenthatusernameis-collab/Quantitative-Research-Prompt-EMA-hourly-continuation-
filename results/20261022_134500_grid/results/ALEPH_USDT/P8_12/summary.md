# EMA Hourly Continuation — ALEPH/USDT P8_12

**Symbol:** ALEPH/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 710 |
| net_profit_factor | 0.2105 |
| net_win_rate | 0.3451 |
| gross_profit_factor | 0.6865 |
| gross_win_rate | 0.4070 |
| sharpe_ratio | -15.3939 |
| sortino_ratio | -8.0173 |
| max_drawdown | 0.9975 |
| cagr | -0.9874 |
| net_avg_win | 10.8524 |
| net_avg_loss | -27.1696 |
| avg_hold_time_bars | 3.0056 |
| exposure | 0.1778 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

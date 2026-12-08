# EMA Hourly Continuation — DMTR/USDT P8_20

**Symbol:** DMTR/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 776 |
| net_profit_factor | 0.3695 |
| net_win_rate | 0.4098 |
| gross_profit_factor | 0.7534 |
| gross_win_rate | 0.4381 |
| sharpe_ratio | -11.3455 |
| sortino_ratio | -6.0798 |
| max_drawdown | 0.9844 |
| cagr | -0.9510 |
| net_avg_win | 18.1305 |
| net_avg_loss | -34.0722 |
| avg_hold_time_bars | 3.5760 |
| exposure | 0.2313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

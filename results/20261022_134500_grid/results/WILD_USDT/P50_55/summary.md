# EMA Hourly Continuation — WILD/USDT P50_55

**Symbol:** WILD/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.3441 |
| net_win_rate | 0.3814 |
| gross_profit_factor | 0.7720 |
| gross_win_rate | 0.3985 |
| sharpe_ratio | -9.5417 |
| sortino_ratio | -3.6968 |
| max_drawdown | 0.9273 |
| cagr | -0.8525 |
| net_avg_win | 31.1831 |
| net_avg_loss | -55.8815 |
| avg_hold_time_bars | 3.3496 |
| exposure | 0.1142 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TLM/USDT P50_55

**Symbol:** TLM/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 483 |
| net_profit_factor | 0.1696 |
| net_win_rate | 0.2940 |
| gross_profit_factor | 0.6199 |
| gross_win_rate | 0.3934 |
| sharpe_ratio | -13.7828 |
| sortino_ratio | -6.0457 |
| max_drawdown | 0.9882 |
| cagr | -0.9597 |
| net_avg_win | 14.2100 |
| net_avg_loss | -34.8952 |
| avg_hold_time_bars | 2.2360 |
| exposure | 0.0893 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

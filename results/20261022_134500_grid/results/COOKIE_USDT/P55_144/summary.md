# EMA Hourly Continuation — COOKIE/USDT P55_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 260 |
| net_profit_factor | 0.5859 |
| net_win_rate | 0.4615 |
| gross_profit_factor | 0.8745 |
| gross_win_rate | 0.4692 |
| sharpe_ratio | -3.5633 |
| sortino_ratio | -1.1045 |
| max_drawdown | 0.5222 |
| cagr | -0.4039 |
| net_avg_win | 59.8544 |
| net_avg_loss | -87.5633 |
| avg_hold_time_bars | 11.8077 |
| exposure | 0.2558 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

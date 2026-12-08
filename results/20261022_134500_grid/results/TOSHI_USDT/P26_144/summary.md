# EMA Hourly Continuation — TOSHI/USDT P26_144

**Symbol:** TOSHI/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.6217 |
| net_win_rate | 0.4791 |
| gross_profit_factor | 0.9373 |
| gross_win_rate | 0.4887 |
| sharpe_ratio | -3.4855 |
| sortino_ratio | -1.1542 |
| max_drawdown | 0.5669 |
| cagr | -0.4317 |
| net_avg_win | 59.7559 |
| net_avg_loss | -88.4040 |
| avg_hold_time_bars | 18.2283 |
| exposure | 0.4686 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

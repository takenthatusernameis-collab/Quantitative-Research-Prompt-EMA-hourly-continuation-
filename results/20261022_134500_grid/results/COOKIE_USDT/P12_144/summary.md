# EMA Hourly Continuation — COOKIE/USDT P12_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 283 |
| net_profit_factor | 0.6372 |
| net_win_rate | 0.4664 |
| gross_profit_factor | 0.8938 |
| gross_win_rate | 0.4735 |
| sharpe_ratio | -3.1346 |
| sortino_ratio | -1.0034 |
| max_drawdown | 0.4895 |
| cagr | -0.3779 |
| net_avg_win | 63.5891 |
| net_avg_loss | -87.2429 |
| avg_hold_time_bars | 28.9929 |
| exposure | 0.6837 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

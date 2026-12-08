# EMA Hourly Continuation — FORT/USDT P26_144

**Symbol:** FORT/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.5324 |
| net_win_rate | 0.4232 |
| gross_profit_factor | 0.7704 |
| gross_win_rate | 0.4261 |
| sharpe_ratio | -5.0515 |
| sortino_ratio | -1.7821 |
| max_drawdown | 0.6945 |
| cagr | -0.5687 |
| net_avg_win | 53.5671 |
| net_avg_loss | -73.8159 |
| avg_hold_time_bars | 13.8899 |
| exposure | 0.3961 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

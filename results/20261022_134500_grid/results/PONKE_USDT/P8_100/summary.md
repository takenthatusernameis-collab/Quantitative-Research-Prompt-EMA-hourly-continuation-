# EMA Hourly Continuation — PONKE/USDT P8_100

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 399 |
| net_profit_factor | 0.5567 |
| net_win_rate | 0.4185 |
| gross_profit_factor | 0.7846 |
| gross_win_rate | 0.4236 |
| sharpe_ratio | -5.4587 |
| sortino_ratio | -2.0644 |
| max_drawdown | 0.7401 |
| cagr | -0.6231 |
| net_avg_win | 55.6666 |
| net_avg_loss | -71.9724 |
| avg_hold_time_bars | 21.0902 |
| exposure | 0.6956 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

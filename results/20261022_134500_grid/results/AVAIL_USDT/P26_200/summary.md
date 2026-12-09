# EMA Hourly Continuation — AVAIL/USDT P26_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 237 |
| net_profit_factor | 0.4893 |
| net_win_rate | 0.4219 |
| gross_profit_factor | 0.6949 |
| gross_win_rate | 0.4219 |
| sharpe_ratio | -4.1059 |
| sortino_ratio | -1.1939 |
| max_drawdown | 0.6087 |
| cagr | -0.4352 |
| net_avg_win | 51.9937 |
| net_avg_loss | -77.5679 |
| avg_hold_time_bars | 29.4641 |
| exposure | 0.5819 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

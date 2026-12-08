# EMA Hourly Continuation — CVC/USDT P26_34

**Symbol:** CVC/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 413 |
| net_profit_factor | 0.2890 |
| net_win_rate | 0.4019 |
| gross_profit_factor | 0.8981 |
| gross_win_rate | 0.4528 |
| sharpe_ratio | -9.5962 |
| sortino_ratio | -3.8099 |
| max_drawdown | 0.9319 |
| cagr | -0.8581 |
| net_avg_win | 22.8029 |
| net_avg_loss | -53.0189 |
| avg_hold_time_bars | 4.8959 |
| exposure | 0.1685 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

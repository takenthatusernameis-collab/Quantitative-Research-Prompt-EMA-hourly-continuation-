# EMA Hourly Continuation — OVR/USDT P34_100

**Symbol:** OVR/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 224 |
| net_profit_factor | 0.5100 |
| net_win_rate | 0.4598 |
| gross_profit_factor | 0.9324 |
| gross_win_rate | 0.4866 |
| sharpe_ratio | -4.0873 |
| sortino_ratio | -1.1647 |
| max_drawdown | 0.5579 |
| cagr | -0.4317 |
| net_avg_win | 54.4448 |
| net_avg_loss | -90.8812 |
| avg_hold_time_bars | 12.3214 |
| exposure | 0.2300 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

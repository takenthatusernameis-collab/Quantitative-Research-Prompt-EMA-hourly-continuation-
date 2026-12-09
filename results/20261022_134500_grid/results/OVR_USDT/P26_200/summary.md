# EMA Hourly Continuation — OVR/USDT P26_200

**Symbol:** OVR/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 134 |
| net_profit_factor | 0.6255 |
| net_win_rate | 0.4776 |
| gross_profit_factor | 0.9641 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -2.1842 |
| sortino_ratio | -0.4762 |
| max_drawdown | 0.3141 |
| cagr | -0.2102 |
| net_avg_win | 72.0607 |
| net_avg_loss | -105.3356 |
| avg_hold_time_bars | 50.0448 |
| exposure | 0.5588 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

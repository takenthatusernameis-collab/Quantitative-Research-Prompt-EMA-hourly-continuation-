# EMA Hourly Continuation — HFT/USDT P21_200

**Symbol:** HFT/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.6460 |
| net_win_rate | 0.4691 |
| gross_profit_factor | 0.8814 |
| gross_win_rate | 0.4733 |
| sharpe_ratio | -2.8034 |
| sortino_ratio | -0.8279 |
| max_drawdown | 0.4304 |
| cagr | -0.3255 |
| net_avg_win | 67.1460 |
| net_avg_loss | -91.8602 |
| avg_hold_time_bars | 31.1893 |
| exposure | 0.6264 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

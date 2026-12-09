# EMA Hourly Continuation — OVR/USDT P12_200

**Symbol:** OVR/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 142 |
| net_profit_factor | 0.5127 |
| net_win_rate | 0.4366 |
| gross_profit_factor | 0.7774 |
| gross_win_rate | 0.4437 |
| sharpe_ratio | -3.1135 |
| sortino_ratio | -0.7030 |
| max_drawdown | 0.4364 |
| cagr | -0.2932 |
| net_avg_win | 64.1947 |
| net_avg_loss | -97.0343 |
| avg_hold_time_bars | 60.9225 |
| exposure | 0.7209 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

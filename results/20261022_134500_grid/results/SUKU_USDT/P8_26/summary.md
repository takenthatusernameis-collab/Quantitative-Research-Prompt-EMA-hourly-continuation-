# EMA Hourly Continuation — SUKU/USDT P8_26

**Symbol:** SUKU/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1160 |
| net_profit_factor | 0.4633 |
| net_win_rate | 0.4216 |
| gross_profit_factor | 0.9259 |
| gross_win_rate | 0.4422 |
| sharpe_ratio | -9.2847 |
| sortino_ratio | -4.4713 |
| max_drawdown | 0.9960 |
| cagr | -0.8883 |
| net_avg_win | 17.5834 |
| net_avg_loss | -27.6566 |
| avg_hold_time_bars | 5.3922 |
| exposure | 0.2843 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — XAVA/USDT P12_26

**Symbol:** XAVA/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 635 |
| net_profit_factor | 0.1139 |
| net_win_rate | 0.2520 |
| gross_profit_factor | 0.5285 |
| gross_win_rate | 0.3165 |
| sharpe_ratio | -18.7104 |
| sortino_ratio | -9.7037 |
| max_drawdown | 0.9994 |
| cagr | -0.9956 |
| net_avg_win | 8.0320 |
| net_avg_loss | -23.7457 |
| avg_hold_time_bars | 4.7717 |
| exposure | 0.2525 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

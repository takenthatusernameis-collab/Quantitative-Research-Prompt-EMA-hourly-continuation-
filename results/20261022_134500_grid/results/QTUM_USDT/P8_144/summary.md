# EMA Hourly Continuation — QTUM/USDT P8_144

**Symbol:** QTUM/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 106 |
| net_profit_factor | 0.7743 |
| net_win_rate | 0.4906 |
| gross_profit_factor | 0.9727 |
| gross_win_rate | 0.4906 |
| sharpe_ratio | -1.1067 |
| sortino_ratio | -0.2193 |
| max_drawdown | 0.1692 |
| cagr | -0.0976 |
| net_avg_win | 86.5700 |
| net_avg_loss | -107.6623 |
| avg_hold_time_bars | 98.3962 |
| exposure | 0.8692 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

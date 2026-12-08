# EMA Hourly Continuation — XAVA/USDT P8_144

**Symbol:** XAVA/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 214 |
| net_profit_factor | 0.5130 |
| net_win_rate | 0.4439 |
| gross_profit_factor | 0.8187 |
| gross_win_rate | 0.4579 |
| sharpe_ratio | -3.9405 |
| sortino_ratio | -1.0848 |
| max_drawdown | 0.5763 |
| cagr | -0.4194 |
| net_avg_win | 58.2261 |
| net_avg_loss | -90.6155 |
| avg_hold_time_bars | 42.0981 |
| exposure | 0.7508 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

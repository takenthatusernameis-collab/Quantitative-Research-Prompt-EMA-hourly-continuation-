# EMA Hourly Continuation — PEAQ/USDT P21_144

**Symbol:** PEAQ/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 280 |
| net_profit_factor | 0.6670 |
| net_win_rate | 0.4821 |
| gross_profit_factor | 0.9428 |
| gross_win_rate | 0.4929 |
| sharpe_ratio | -2.6865 |
| sortino_ratio | -0.8576 |
| max_drawdown | 0.4692 |
| cagr | -0.3354 |
| net_avg_win | 63.5898 |
| net_avg_loss | -88.7594 |
| avg_hold_time_bars | 21.9464 |
| exposure | 0.5121 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

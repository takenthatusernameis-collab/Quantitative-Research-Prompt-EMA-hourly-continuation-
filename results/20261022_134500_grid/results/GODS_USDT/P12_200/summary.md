# EMA Hourly Continuation — GODS/USDT P12_200

**Symbol:** GODS/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.6458 |
| net_win_rate | 0.4714 |
| gross_profit_factor | 0.9162 |
| gross_win_rate | 0.4758 |
| sharpe_ratio | -2.8577 |
| sortino_ratio | -0.8197 |
| max_drawdown | 0.4150 |
| cagr | -0.3204 |
| net_avg_win | 70.0042 |
| net_avg_loss | -96.6616 |
| avg_hold_time_bars | 34.4317 |
| exposure | 0.6513 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

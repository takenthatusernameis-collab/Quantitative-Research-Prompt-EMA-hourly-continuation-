# EMA Hourly Continuation — LMWR/USDT P20_144

**Symbol:** LMWR/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 375 |
| net_profit_factor | 0.5121 |
| net_win_rate | 0.4320 |
| gross_profit_factor | 0.7573 |
| gross_win_rate | 0.4427 |
| sharpe_ratio | -5.2365 |
| sortino_ratio | -1.9396 |
| max_drawdown | 0.7371 |
| cagr | -0.5988 |
| net_avg_win | 46.2365 |
| net_avg_loss | -68.6761 |
| avg_hold_time_bars | 17.5440 |
| exposure | 0.5483 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GODS/USDT P34_200

**Symbol:** GODS/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.5906 |
| net_win_rate | 0.4682 |
| gross_profit_factor | 0.8674 |
| gross_win_rate | 0.4682 |
| sharpe_ratio | -3.1304 |
| sortino_ratio | -0.8940 |
| max_drawdown | 0.4382 |
| cagr | -0.3373 |
| net_avg_win | 60.3373 |
| net_avg_loss | -89.9383 |
| avg_hold_time_bars | 24.7273 |
| exposure | 0.4533 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

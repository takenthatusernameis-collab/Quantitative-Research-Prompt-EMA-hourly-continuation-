# EMA Hourly Continuation — ALEPH/USDT P21_200

**Symbol:** ALEPH/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 263 |
| net_profit_factor | 0.5019 |
| net_win_rate | 0.4297 |
| gross_profit_factor | 0.7488 |
| gross_win_rate | 0.4411 |
| sharpe_ratio | -4.3646 |
| sortino_ratio | -1.3379 |
| max_drawdown | 0.6152 |
| cagr | -0.4772 |
| net_avg_win | 52.4783 |
| net_avg_loss | -78.7750 |
| avg_hold_time_bars | 22.2091 |
| exposure | 0.4868 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

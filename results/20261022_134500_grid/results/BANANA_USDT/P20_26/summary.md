# EMA Hourly Continuation — BANANA/USDT P20_26

**Symbol:** BANANA/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 652 |
| net_profit_factor | 0.2409 |
| net_win_rate | 0.3482 |
| gross_profit_factor | 0.7542 |
| gross_win_rate | 0.4294 |
| sharpe_ratio | -13.8565 |
| sortino_ratio | -6.9709 |
| max_drawdown | 0.9926 |
| cagr | -0.9711 |
| net_avg_win | 13.8749 |
| net_avg_loss | -30.7642 |
| avg_hold_time_bars | 2.5844 |
| exposure | 0.1393 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

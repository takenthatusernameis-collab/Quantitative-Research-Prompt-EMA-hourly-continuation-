# EMA Hourly Continuation — GRASS/USDT P144_200

**Symbol:** GRASS/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.4968 |
| net_win_rate | 0.4416 |
| gross_profit_factor | 0.8245 |
| gross_win_rate | 0.4589 |
| sharpe_ratio | -4.0600 |
| sortino_ratio | -1.1784 |
| max_drawdown | 0.5422 |
| cagr | -0.4309 |
| net_avg_win | 52.0731 |
| net_avg_loss | -82.8782 |
| avg_hold_time_bars | 4.4848 |
| exposure | 0.0863 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

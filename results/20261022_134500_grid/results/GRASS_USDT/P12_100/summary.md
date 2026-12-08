# EMA Hourly Continuation — GRASS/USDT P12_100

**Symbol:** GRASS/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.5906 |
| net_win_rate | 0.4613 |
| gross_profit_factor | 0.8582 |
| gross_win_rate | 0.4724 |
| sharpe_ratio | -3.8135 |
| sortino_ratio | -1.3845 |
| max_drawdown | 0.6022 |
| cagr | -0.4811 |
| net_avg_win | 51.2179 |
| net_avg_loss | -74.2688 |
| avg_hold_time_bars | 19.3149 |
| exposure | 0.5827 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

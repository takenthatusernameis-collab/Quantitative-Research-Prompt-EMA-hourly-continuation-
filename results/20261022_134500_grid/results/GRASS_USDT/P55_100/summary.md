# EMA Hourly Continuation — GRASS/USDT P55_100

**Symbol:** GRASS/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 394 |
| net_profit_factor | 0.6291 |
| net_win_rate | 0.4746 |
| gross_profit_factor | 0.9773 |
| gross_win_rate | 0.4848 |
| sharpe_ratio | -4.1282 |
| sortino_ratio | -1.5801 |
| max_drawdown | 0.6414 |
| cagr | -0.5199 |
| net_avg_win | 57.4971 |
| net_avg_loss | -82.5688 |
| avg_hold_time_bars | 5.3046 |
| exposure | 0.1742 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

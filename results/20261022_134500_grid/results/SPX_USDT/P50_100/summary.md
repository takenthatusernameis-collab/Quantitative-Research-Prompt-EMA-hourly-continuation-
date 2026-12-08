# EMA Hourly Continuation — SPX/USDT P50_100

**Symbol:** SPX/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.5876 |
| net_win_rate | 0.4768 |
| gross_profit_factor | 0.9631 |
| gross_win_rate | 0.4871 |
| sharpe_ratio | -4.7470 |
| sortino_ratio | -1.7614 |
| max_drawdown | 0.7120 |
| cagr | -0.5810 |
| net_avg_win | 53.8516 |
| net_avg_loss | -83.5223 |
| avg_hold_time_bars | 5.0387 |
| exposure | 0.1616 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

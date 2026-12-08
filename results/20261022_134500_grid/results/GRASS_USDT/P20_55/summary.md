# EMA Hourly Continuation — GRASS/USDT P20_55

**Symbol:** GRASS/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 512 |
| net_profit_factor | 0.6096 |
| net_win_rate | 0.4863 |
| gross_profit_factor | 1.0327 |
| gross_win_rate | 0.5039 |
| sharpe_ratio | -4.6391 |
| sortino_ratio | -1.9834 |
| max_drawdown | 0.7420 |
| cagr | -0.6205 |
| net_avg_win | 46.0764 |
| net_avg_loss | -71.5621 |
| avg_hold_time_bars | 6.7852 |
| exposure | 0.2895 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

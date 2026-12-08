# EMA Hourly Continuation — GRASS/USDT P12_50

**Symbol:** GRASS/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 572 |
| net_profit_factor | 0.6122 |
| net_win_rate | 0.4878 |
| gross_profit_factor | 0.9451 |
| gross_win_rate | 0.4930 |
| sharpe_ratio | -4.5839 |
| sortino_ratio | -2.0995 |
| max_drawdown | 0.7605 |
| cagr | -0.6307 |
| net_avg_win | 42.1180 |
| net_avg_loss | -65.5156 |
| avg_hold_time_bars | 8.1259 |
| exposure | 0.3873 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

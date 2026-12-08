# EMA Hourly Continuation — LRC/USDT P8_12

**Symbol:** LRC/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1143 |
| net_profit_factor | 0.2028 |
| net_win_rate | 0.2878 |
| gross_profit_factor | 0.6409 |
| gross_win_rate | 0.3342 |
| sharpe_ratio | -22.5787 |
| sortino_ratio | -15.1440 |
| max_drawdown | 1.0000 |
| cagr | -0.9997 |
| net_avg_win | 7.7323 |
| net_avg_loss | -15.4100 |
| avg_hold_time_bars | 2.0350 |
| exposure | 0.1938 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

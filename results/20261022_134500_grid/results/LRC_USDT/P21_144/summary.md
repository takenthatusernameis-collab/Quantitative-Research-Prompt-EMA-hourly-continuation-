# EMA Hourly Continuation — LRC/USDT P21_144

**Symbol:** LRC/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 415 |
| net_profit_factor | 0.4647 |
| net_win_rate | 0.4096 |
| gross_profit_factor | 0.6912 |
| gross_win_rate | 0.4096 |
| sharpe_ratio | -6.4263 |
| sortino_ratio | -2.4978 |
| max_drawdown | 0.8086 |
| cagr | -0.6989 |
| net_avg_win | 41.2031 |
| net_avg_loss | -61.5199 |
| avg_hold_time_bars | 14.5542 |
| exposure | 0.5033 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

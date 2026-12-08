# EMA Hourly Continuation — LRC/USDT P12_21

**Symbol:** LRC/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 968 |
| net_profit_factor | 0.2675 |
| net_win_rate | 0.3244 |
| gross_profit_factor | 0.6918 |
| gross_win_rate | 0.3574 |
| sharpe_ratio | -18.3283 |
| sortino_ratio | -11.1620 |
| max_drawdown | 0.9996 |
| cagr | -0.9968 |
| net_avg_win | 11.6264 |
| net_avg_loss | -20.8668 |
| avg_hold_time_bars | 2.5031 |
| exposure | 0.2019 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

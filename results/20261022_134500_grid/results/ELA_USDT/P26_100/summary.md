# EMA Hourly Continuation — ELA/USDT P26_100

**Symbol:** ELA/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.3851 |
| net_win_rate | 0.4023 |
| gross_profit_factor | 0.6293 |
| gross_win_rate | 0.4023 |
| sharpe_ratio | -7.1201 |
| sortino_ratio | -2.8337 |
| max_drawdown | 0.8511 |
| cagr | -0.7477 |
| net_avg_win | 30.0175 |
| net_avg_loss | -52.4588 |
| avg_hold_time_bars | 9.4477 |
| exposure | 0.3464 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

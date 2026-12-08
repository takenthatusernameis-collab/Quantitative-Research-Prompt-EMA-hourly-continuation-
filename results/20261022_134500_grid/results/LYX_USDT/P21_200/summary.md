# EMA Hourly Continuation — LYX/USDT P21_200

**Symbol:** LYX/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 264 |
| net_profit_factor | 0.7370 |
| net_win_rate | 0.4848 |
| gross_profit_factor | 0.9331 |
| gross_win_rate | 0.4848 |
| sharpe_ratio | -2.0501 |
| sortino_ratio | -0.6408 |
| max_drawdown | 0.3778 |
| cagr | -0.2584 |
| net_avg_win | 73.5702 |
| net_avg_loss | -93.9467 |
| avg_hold_time_bars | 28.3788 |
| exposure | 0.6243 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

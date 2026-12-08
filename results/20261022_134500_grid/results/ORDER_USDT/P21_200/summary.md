# EMA Hourly Continuation — ORDER/USDT P21_200

**Symbol:** ORDER/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 196 |
| net_profit_factor | 0.6853 |
| net_win_rate | 0.4796 |
| gross_profit_factor | 0.9115 |
| gross_win_rate | 0.4796 |
| sharpe_ratio | -2.1592 |
| sortino_ratio | -0.5769 |
| max_drawdown | 0.3356 |
| cagr | -0.2400 |
| net_avg_win | 72.5872 |
| net_avg_loss | -97.6134 |
| avg_hold_time_bars | 39.3724 |
| exposure | 0.6431 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

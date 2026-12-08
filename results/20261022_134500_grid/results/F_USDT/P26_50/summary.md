# EMA Hourly Continuation — F/USDT P26_50

**Symbol:** F/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 486 |
| net_profit_factor | 0.4285 |
| net_win_rate | 0.4033 |
| gross_profit_factor | 0.8287 |
| gross_win_rate | 0.4342 |
| sharpe_ratio | -8.7520 |
| sortino_ratio | -3.7030 |
| max_drawdown | 0.9221 |
| cagr | -0.8420 |
| net_avg_win | 35.1918 |
| net_avg_loss | -55.5133 |
| avg_hold_time_bars | 6.1276 |
| exposure | 0.2482 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

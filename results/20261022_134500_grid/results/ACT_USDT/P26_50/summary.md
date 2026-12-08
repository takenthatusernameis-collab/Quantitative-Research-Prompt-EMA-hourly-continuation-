# EMA Hourly Continuation — ACT/USDT P26_50

**Symbol:** ACT/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 398 |
| net_profit_factor | 0.5177 |
| net_win_rate | 0.4322 |
| gross_profit_factor | 0.8093 |
| gross_win_rate | 0.4372 |
| sharpe_ratio | -5.9574 |
| sortino_ratio | -2.2667 |
| max_drawdown | 0.7838 |
| cagr | -0.6624 |
| net_avg_win | 48.3112 |
| net_avg_loss | -71.0159 |
| avg_hold_time_bars | 7.2613 |
| exposure | 0.2408 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

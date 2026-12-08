# EMA Hourly Continuation — BAN/USDT P26_50

**Symbol:** BAN/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 532 |
| net_profit_factor | 0.3372 |
| net_win_rate | 0.3797 |
| gross_profit_factor | 0.6482 |
| gross_win_rate | 0.4060 |
| sharpe_ratio | -10.2131 |
| sortino_ratio | -4.5144 |
| max_drawdown | 0.9559 |
| cagr | -0.8952 |
| net_avg_win | 24.0438 |
| net_avg_loss | -43.6411 |
| avg_hold_time_bars | 5.2199 |
| exposure | 0.2314 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

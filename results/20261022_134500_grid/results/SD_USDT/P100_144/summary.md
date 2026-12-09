# EMA Hourly Continuation — SD/USDT P100_144

**Symbol:** SD/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.3824 |
| net_win_rate | 0.3799 |
| gross_profit_factor | 0.6955 |
| gross_win_rate | 0.3943 |
| sharpe_ratio | -6.7611 |
| sortino_ratio | -2.1593 |
| max_drawdown | 0.7726 |
| cagr | -0.6479 |
| net_avg_win | 44.5948 |
| net_avg_loss | -71.4487 |
| avg_hold_time_bars | 6.5842 |
| exposure | 0.1519 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

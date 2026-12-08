# EMA Hourly Continuation — COW/USDT P21_89

**Symbol:** COW/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.5737 |
| net_win_rate | 0.4603 |
| gross_profit_factor | 0.8742 |
| gross_win_rate | 0.4667 |
| sharpe_ratio | -4.0513 |
| sortino_ratio | -1.3761 |
| max_drawdown | 0.6003 |
| cagr | -0.4732 |
| net_avg_win | 54.5066 |
| net_avg_loss | -81.0356 |
| avg_hold_time_bars | 16.1111 |
| exposure | 0.4195 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

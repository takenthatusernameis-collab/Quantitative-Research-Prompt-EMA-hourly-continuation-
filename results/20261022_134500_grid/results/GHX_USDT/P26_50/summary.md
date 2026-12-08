# EMA Hourly Continuation — GHX/USDT P26_50

**Symbol:** GHX/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 523 |
| net_profit_factor | 0.2119 |
| net_win_rate | 0.3250 |
| gross_profit_factor | 0.4612 |
| gross_win_rate | 0.3461 |
| sharpe_ratio | -12.5826 |
| sortino_ratio | -5.6023 |
| max_drawdown | 0.9798 |
| cagr | -0.9421 |
| net_avg_win | 15.4931 |
| net_avg_loss | -35.2182 |
| avg_hold_time_bars | 4.3709 |
| exposure | 0.1905 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

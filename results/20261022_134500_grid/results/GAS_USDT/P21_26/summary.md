# EMA Hourly Continuation — GAS/USDT P21_26

**Symbol:** GAS/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 630 |
| net_profit_factor | 0.1533 |
| net_win_rate | 0.3111 |
| gross_profit_factor | 0.7263 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -16.0091 |
| sortino_ratio | -8.0659 |
| max_drawdown | 0.9972 |
| cagr | -0.9861 |
| net_avg_win | 9.2143 |
| net_avg_loss | -27.1371 |
| avg_hold_time_bars | 2.9635 |
| exposure | 0.1556 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

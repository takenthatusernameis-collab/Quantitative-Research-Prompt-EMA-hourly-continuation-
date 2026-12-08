# EMA Hourly Continuation — GAS/USDT P21_50

**Symbol:** GAS/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 514 |
| net_profit_factor | 0.3682 |
| net_win_rate | 0.3969 |
| gross_profit_factor | 0.7963 |
| gross_win_rate | 0.4319 |
| sharpe_ratio | -9.5232 |
| sortino_ratio | -4.1798 |
| max_drawdown | 0.9411 |
| cagr | -0.8692 |
| net_avg_win | 26.8077 |
| net_avg_loss | -47.9100 |
| avg_hold_time_bars | 5.5623 |
| exposure | 0.2382 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

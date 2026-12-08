# EMA Hourly Continuation — ESE/USDT P20_26

**Symbol:** ESE/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1078 |
| net_profit_factor | 0.2224 |
| net_win_rate | 0.3525 |
| gross_profit_factor | 0.6331 |
| gross_win_rate | 0.3785 |
| sharpe_ratio | -13.9222 |
| sortino_ratio | -6.5587 |
| max_drawdown | 0.9999 |
| cagr | -0.9746 |
| net_avg_win | 7.5250 |
| net_avg_loss | -18.4220 |
| avg_hold_time_bars | 3.4137 |
| exposure | 0.1673 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

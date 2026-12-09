# EMA Hourly Continuation — HFT/USDT P21_50

**Symbol:** HFT/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 648 |
| net_profit_factor | 0.3797 |
| net_win_rate | 0.3858 |
| gross_profit_factor | 0.6809 |
| gross_win_rate | 0.3920 |
| sharpe_ratio | -10.1492 |
| sortino_ratio | -4.8824 |
| max_drawdown | 0.9651 |
| cagr | -0.9098 |
| net_avg_win | 23.6030 |
| net_avg_loss | -39.0460 |
| avg_hold_time_bars | 4.1574 |
| exposure | 0.2227 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

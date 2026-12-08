# EMA Hourly Continuation — C98/USDT P20_50

**Symbol:** C98/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 526 |
| net_profit_factor | 0.4658 |
| net_win_rate | 0.4392 |
| gross_profit_factor | 0.8538 |
| gross_win_rate | 0.4658 |
| sharpe_ratio | -7.1855 |
| sortino_ratio | -3.1661 |
| max_drawdown | 0.8839 |
| cagr | -0.7816 |
| net_avg_win | 33.0566 |
| net_avg_loss | -55.5654 |
| avg_hold_time_bars | 5.8650 |
| exposure | 0.2571 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

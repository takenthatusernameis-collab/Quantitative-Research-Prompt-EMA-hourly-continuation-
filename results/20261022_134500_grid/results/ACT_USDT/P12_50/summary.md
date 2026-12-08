# EMA Hourly Continuation — ACT/USDT P12_50

**Symbol:** ACT/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.5915 |
| net_win_rate | 0.4574 |
| gross_profit_factor | 0.8434 |
| gross_win_rate | 0.4623 |
| sharpe_ratio | -4.3110 |
| sortino_ratio | -1.6679 |
| max_drawdown | 0.6834 |
| cagr | -0.5445 |
| net_avg_win | 50.7921 |
| net_avg_loss | -72.3922 |
| avg_hold_time_bars | 13.0511 |
| exposure | 0.4470 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

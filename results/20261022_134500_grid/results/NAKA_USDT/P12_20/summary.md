# EMA Hourly Continuation — NAKA/USDT P12_20

**Symbol:** NAKA/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 684 |
| net_profit_factor | 0.2649 |
| net_win_rate | 0.3772 |
| gross_profit_factor | 0.6568 |
| gross_win_rate | 0.4401 |
| sharpe_ratio | -13.2786 |
| sortino_ratio | -6.6781 |
| max_drawdown | 0.9932 |
| cagr | -0.9738 |
| net_avg_win | 13.8756 |
| net_avg_loss | -31.7174 |
| avg_hold_time_bars | 2.8757 |
| exposure | 0.1639 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

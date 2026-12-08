# EMA Hourly Continuation — GIGA/USDT P20_21

**Symbol:** GIGA/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 697 |
| net_profit_factor | 0.1926 |
| net_win_rate | 0.3113 |
| gross_profit_factor | 0.5906 |
| gross_win_rate | 0.3673 |
| sharpe_ratio | -16.2953 |
| sortino_ratio | -8.5147 |
| max_drawdown | 0.9982 |
| cagr | -0.9895 |
| net_avg_win | 10.9755 |
| net_avg_loss | -25.7568 |
| avg_hold_time_bars | 2.0846 |
| exposure | 0.1201 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

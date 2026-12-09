# EMA Hourly Continuation — TOKEN/USDT P12_20

**Symbol:** TOKEN/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 781 |
| net_profit_factor | 0.3145 |
| net_win_rate | 0.4033 |
| gross_profit_factor | 0.7603 |
| gross_win_rate | 0.4430 |
| sharpe_ratio | -13.1799 |
| sortino_ratio | -7.1221 |
| max_drawdown | 0.9935 |
| cagr | -0.9746 |
| net_avg_win | 14.4671 |
| net_avg_loss | -31.0981 |
| avg_hold_time_bars | 2.4673 |
| exposure | 0.1606 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TT/USDT P8_12

**Symbol:** TT/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1816 |
| net_profit_factor | 0.1389 |
| net_win_rate | 0.2483 |
| gross_profit_factor | 0.5276 |
| gross_win_rate | 0.2974 |
| sharpe_ratio | -21.8575 |
| sortino_ratio | -13.5330 |
| max_drawdown | 1.0000 |
| cagr | -0.9992 |
| net_avg_win | 3.5768 |
| net_avg_loss | -8.5078 |
| avg_hold_time_bars | 3.0160 |
| exposure | 0.2478 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

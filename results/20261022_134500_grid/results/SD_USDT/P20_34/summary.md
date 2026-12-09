# EMA Hourly Continuation — SD/USDT P20_34

**Symbol:** SD/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 571 |
| net_profit_factor | 0.2960 |
| net_win_rate | 0.3555 |
| gross_profit_factor | 0.6928 |
| gross_win_rate | 0.3818 |
| sharpe_ratio | -12.1807 |
| sortino_ratio | -5.5727 |
| max_drawdown | 0.9826 |
| cagr | -0.9457 |
| net_avg_win | 20.3434 |
| net_avg_loss | -37.9092 |
| avg_hold_time_bars | 4.0525 |
| exposure | 0.1913 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

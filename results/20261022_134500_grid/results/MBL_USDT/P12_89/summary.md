# EMA Hourly Continuation — MBL/USDT P12_89

**Symbol:** MBL/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 509 |
| net_profit_factor | 0.2632 |
| net_win_rate | 0.3792 |
| gross_profit_factor | 0.5446 |
| gross_win_rate | 0.3870 |
| sharpe_ratio | -9.8155 |
| sortino_ratio | -4.1767 |
| max_drawdown | 0.9484 |
| cagr | -0.8824 |
| net_avg_win | 17.5477 |
| net_avg_loss | -40.7168 |
| avg_hold_time_bars | 12.3910 |
| exposure | 0.5213 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

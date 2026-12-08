# EMA Hourly Continuation — SYRUP/USDT P12_34

**Symbol:** SYRUP/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 676 |
| net_profit_factor | 0.5287 |
| net_win_rate | 0.4660 |
| gross_profit_factor | 0.9040 |
| gross_win_rate | 0.4734 |
| sharpe_ratio | -7.1831 |
| sortino_ratio | -3.5509 |
| max_drawdown | 0.9136 |
| cagr | -0.8222 |
| net_avg_win | 32.3369 |
| net_avg_loss | -53.3668 |
| avg_hold_time_bars | 4.9852 |
| exposure | 0.2785 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

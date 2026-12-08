# EMA Hourly Continuation — DMTR/USDT P12_26

**Symbol:** DMTR/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 603 |
| net_profit_factor | 0.3976 |
| net_win_rate | 0.4212 |
| gross_profit_factor | 0.8386 |
| gross_win_rate | 0.4395 |
| sharpe_ratio | -9.7568 |
| sortino_ratio | -4.5782 |
| max_drawdown | 0.9598 |
| cagr | -0.9019 |
| net_avg_win | 24.9034 |
| net_avg_loss | -45.5865 |
| avg_hold_time_bars | 3.7960 |
| exposure | 0.1908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

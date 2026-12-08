# EMA Hourly Continuation — GIGA/USDT P20_26

**Symbol:** GIGA/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 686 |
| net_profit_factor | 0.2999 |
| net_win_rate | 0.3513 |
| gross_profit_factor | 0.6519 |
| gross_win_rate | 0.3834 |
| sharpe_ratio | -13.3852 |
| sortino_ratio | -6.8474 |
| max_drawdown | 0.9908 |
| cagr | -0.9660 |
| net_avg_win | 17.6043 |
| net_avg_loss | -31.7955 |
| avg_hold_time_bars | 2.4840 |
| exposure | 0.1408 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

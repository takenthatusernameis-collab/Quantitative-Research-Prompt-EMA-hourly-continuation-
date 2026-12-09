# EMA Hourly Continuation — POLS/USDT P20_21

**Symbol:** POLS/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 753 |
| net_profit_factor | 0.1451 |
| net_win_rate | 0.2404 |
| gross_profit_factor | 0.5855 |
| gross_win_rate | 0.3015 |
| sharpe_ratio | -19.7331 |
| sortino_ratio | -10.9065 |
| max_drawdown | 0.9997 |
| cagr | -0.9974 |
| net_avg_win | 9.3781 |
| net_avg_loss | -20.4449 |
| avg_hold_time_bars | 3.4887 |
| exposure | 0.2189 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

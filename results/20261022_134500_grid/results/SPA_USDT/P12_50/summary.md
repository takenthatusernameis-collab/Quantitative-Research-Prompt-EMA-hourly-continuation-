# EMA Hourly Continuation — SPA/USDT P12_50

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 510 |
| net_profit_factor | 0.3626 |
| net_win_rate | 0.3725 |
| gross_profit_factor | 0.7023 |
| gross_win_rate | 0.3902 |
| sharpe_ratio | -9.6383 |
| sortino_ratio | -4.1676 |
| max_drawdown | 0.9410 |
| cagr | -0.8714 |
| net_avg_win | 28.1325 |
| net_avg_loss | -46.0716 |
| avg_hold_time_bars | 7.9667 |
| exposure | 0.3386 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

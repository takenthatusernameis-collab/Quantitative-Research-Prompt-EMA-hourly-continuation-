# EMA Hourly Continuation — SPA/USDT P34_50

**Symbol:** SPA/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 479 |
| net_profit_factor | 0.2286 |
| net_win_rate | 0.3549 |
| gross_profit_factor | 0.6323 |
| gross_win_rate | 0.3883 |
| sharpe_ratio | -11.6311 |
| sortino_ratio | -4.9593 |
| max_drawdown | 0.9710 |
| cagr | -0.9236 |
| net_avg_win | 16.9190 |
| net_avg_loss | -40.7152 |
| avg_hold_time_bars | 4.0355 |
| exposure | 0.1611 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

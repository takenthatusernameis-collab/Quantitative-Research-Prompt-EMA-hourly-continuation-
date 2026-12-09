# EMA Hourly Continuation — SPA/USDT P20_26

**Symbol:** SPA/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 565 |
| net_profit_factor | 0.1734 |
| net_win_rate | 0.3080 |
| gross_profit_factor | 0.6383 |
| gross_win_rate | 0.3752 |
| sharpe_ratio | -14.9102 |
| sortino_ratio | -7.0811 |
| max_drawdown | 0.9945 |
| cagr | -0.9772 |
| net_avg_win | 11.9897 |
| net_avg_loss | -30.7665 |
| avg_hold_time_bars | 3.0142 |
| exposure | 0.1419 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

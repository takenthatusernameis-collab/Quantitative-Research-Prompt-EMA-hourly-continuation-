# EMA Hourly Continuation — DRIFT/USDT P12_50

**Symbol:** DRIFT/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.5911 |
| net_win_rate | 0.4544 |
| gross_profit_factor | 0.8997 |
| gross_win_rate | 0.4726 |
| sharpe_ratio | -5.4333 |
| sortino_ratio | -2.4354 |
| max_drawdown | 0.8158 |
| cagr | -0.6848 |
| net_avg_win | 46.1059 |
| net_avg_loss | -64.9615 |
| avg_hold_time_bars | 7.8723 |
| exposure | 0.3595 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

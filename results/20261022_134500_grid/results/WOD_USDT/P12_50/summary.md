# EMA Hourly Continuation — WOD/USDT P12_50

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 530 |
| net_profit_factor | 0.4207 |
| net_win_rate | 0.4245 |
| gross_profit_factor | 0.8680 |
| gross_win_rate | 0.4472 |
| sharpe_ratio | -7.6285 |
| sortino_ratio | -3.2960 |
| max_drawdown | 0.9037 |
| cagr | -0.8155 |
| net_avg_win | 29.0828 |
| net_avg_loss | -51.0021 |
| avg_hold_time_bars | 8.1396 |
| exposure | 0.3595 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

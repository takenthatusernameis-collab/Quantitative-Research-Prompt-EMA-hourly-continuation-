# EMA Hourly Continuation — LYX/USDT P8_20

**Symbol:** LYX/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1045 |
| net_profit_factor | 0.2682 |
| net_win_rate | 0.3139 |
| gross_profit_factor | 0.5412 |
| gross_win_rate | 0.3311 |
| sharpe_ratio | -17.8533 |
| sortino_ratio | -11.0462 |
| max_drawdown | 0.9996 |
| cagr | -0.9967 |
| net_avg_win | 11.1685 |
| net_avg_loss | -19.0507 |
| avg_hold_time_bars | 2.7579 |
| exposure | 0.2402 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

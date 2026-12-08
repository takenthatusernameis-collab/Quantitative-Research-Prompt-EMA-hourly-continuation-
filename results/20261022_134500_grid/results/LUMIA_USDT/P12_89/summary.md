# EMA Hourly Continuation — LUMIA/USDT P12_89

**Symbol:** LUMIA/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 391 |
| net_profit_factor | 0.7988 |
| net_win_rate | 0.5320 |
| gross_profit_factor | 1.1783 |
| gross_win_rate | 0.5448 |
| sharpe_ratio | -1.6999 |
| sortino_ratio | -0.6477 |
| max_drawdown | 0.3852 |
| cagr | -0.2630 |
| net_avg_win | 65.6570 |
| net_avg_loss | -93.4211 |
| avg_hold_time_bars | 16.8721 |
| exposure | 0.5453 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

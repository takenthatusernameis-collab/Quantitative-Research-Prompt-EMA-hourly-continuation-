# EMA Hourly Continuation — COW/USDT P26_144

**Symbol:** COW/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 237 |
| net_profit_factor | 0.7440 |
| net_win_rate | 0.4937 |
| gross_profit_factor | 1.0688 |
| gross_win_rate | 0.5105 |
| sharpe_ratio | -1.9706 |
| sortino_ratio | -0.5763 |
| max_drawdown | 0.3553 |
| cagr | -0.2391 |
| net_avg_win | 78.0921 |
| net_avg_loss | -102.3352 |
| avg_hold_time_bars | 24.5359 |
| exposure | 0.4807 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

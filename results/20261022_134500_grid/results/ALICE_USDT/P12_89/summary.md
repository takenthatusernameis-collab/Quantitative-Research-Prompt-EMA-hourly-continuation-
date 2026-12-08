# EMA Hourly Continuation — ALICE/USDT P12_89

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 457 |
| net_profit_factor | 0.5718 |
| net_win_rate | 0.4398 |
| gross_profit_factor | 0.8291 |
| gross_win_rate | 0.4530 |
| sharpe_ratio | -5.2921 |
| sortino_ratio | -2.1649 |
| max_drawdown | 0.7541 |
| cagr | -0.6376 |
| net_avg_win | 49.8988 |
| net_avg_loss | -68.5156 |
| avg_hold_time_bars | 12.7440 |
| exposure | 0.4853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

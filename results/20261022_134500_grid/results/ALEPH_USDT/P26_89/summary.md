# EMA Hourly Continuation — ALEPH/USDT P26_89

**Symbol:** ALEPH/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 348 |
| net_profit_factor | 0.4613 |
| net_win_rate | 0.4454 |
| gross_profit_factor | 0.7721 |
| gross_win_rate | 0.4540 |
| sharpe_ratio | -5.4087 |
| sortino_ratio | -1.9002 |
| max_drawdown | 0.7340 |
| cagr | -0.6107 |
| net_avg_win | 40.0726 |
| net_avg_loss | -69.7666 |
| avg_hold_time_bars | 9.0460 |
| exposure | 0.2623 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

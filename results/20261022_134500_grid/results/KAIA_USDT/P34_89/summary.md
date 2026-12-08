# EMA Hourly Continuation — KAIA/USDT P34_89

**Symbol:** KAIA/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.3725 |
| net_win_rate | 0.4016 |
| gross_profit_factor | 0.7722 |
| gross_win_rate | 0.4278 |
| sharpe_ratio | -7.7870 |
| sortino_ratio | -2.8862 |
| max_drawdown | 0.8682 |
| cagr | -0.7695 |
| net_avg_win | 33.6916 |
| net_avg_loss | -60.6896 |
| avg_hold_time_bars | 7.8163 |
| exposure | 0.2461 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

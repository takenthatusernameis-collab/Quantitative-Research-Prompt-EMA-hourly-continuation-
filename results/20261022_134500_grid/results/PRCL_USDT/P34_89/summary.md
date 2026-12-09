# EMA Hourly Continuation — PRCL/USDT P34_89

**Symbol:** PRCL/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 473 |
| net_profit_factor | 0.5330 |
| net_win_rate | 0.4355 |
| gross_profit_factor | 0.8289 |
| gross_win_rate | 0.4419 |
| sharpe_ratio | -6.6385 |
| sortino_ratio | -2.7251 |
| max_drawdown | 0.8557 |
| cagr | -0.7395 |
| net_avg_win | 46.7540 |
| net_avg_loss | -67.6826 |
| avg_hold_time_bars | 5.9831 |
| exposure | 0.2339 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

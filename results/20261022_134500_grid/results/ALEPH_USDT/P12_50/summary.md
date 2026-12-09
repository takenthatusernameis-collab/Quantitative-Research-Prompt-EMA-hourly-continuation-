# EMA Hourly Continuation — ALEPH/USDT P12_50

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 473 |
| net_profit_factor | 0.3891 |
| net_win_rate | 0.3932 |
| gross_profit_factor | 0.6663 |
| gross_win_rate | 0.4207 |
| sharpe_ratio | -8.0953 |
| sortino_ratio | -3.3438 |
| max_drawdown | 0.8985 |
| cagr | -0.8064 |
| net_avg_win | 30.6272 |
| net_avg_loss | -51.0160 |
| avg_hold_time_bars | 8.0296 |
| exposure | 0.3165 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

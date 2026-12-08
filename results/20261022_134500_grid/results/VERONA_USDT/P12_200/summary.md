# EMA Hourly Continuation — VERONA/USDT P12_200

**Symbol:** VERONA/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 253 |
| net_profit_factor | 0.5726 |
| net_win_rate | 0.4229 |
| gross_profit_factor | 0.7518 |
| gross_win_rate | 0.4308 |
| sharpe_ratio | -3.5970 |
| sortino_ratio | -1.0906 |
| max_drawdown | 0.5129 |
| cagr | -0.3969 |
| net_avg_win | 62.5885 |
| net_avg_loss | -80.1011 |
| avg_hold_time_bars | 29.9605 |
| exposure | 0.6317 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

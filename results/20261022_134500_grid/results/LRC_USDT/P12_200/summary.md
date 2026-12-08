# EMA Hourly Continuation — LRC/USDT P12_200

**Symbol:** LRC/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 304 |
| net_profit_factor | 0.4420 |
| net_win_rate | 0.3750 |
| gross_profit_factor | 0.6229 |
| gross_win_rate | 0.3849 |
| sharpe_ratio | -5.8211 |
| sortino_ratio | -1.9317 |
| max_drawdown | 0.7216 |
| cagr | -0.5998 |
| net_avg_win | 49.6705 |
| net_avg_loss | -67.4218 |
| avg_hold_time_bars | 28.2862 |
| exposure | 0.7166 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

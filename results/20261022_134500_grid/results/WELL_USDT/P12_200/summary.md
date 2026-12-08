# EMA Hourly Continuation — WELL/USDT P12_200

**Symbol:** WELL/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 182 |
| net_profit_factor | 0.7225 |
| net_win_rate | 0.4780 |
| gross_profit_factor | 0.9458 |
| gross_win_rate | 0.4835 |
| sharpe_ratio | -1.9378 |
| sortino_ratio | -0.4959 |
| max_drawdown | 0.3928 |
| cagr | -0.2123 |
| net_avg_win | 83.4094 |
| net_avg_loss | -105.7305 |
| avg_hold_time_bars | 48.7363 |
| exposure | 0.7392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

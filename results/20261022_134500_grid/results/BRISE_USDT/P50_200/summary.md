# EMA Hourly Continuation — BRISE/USDT P50_200

**Symbol:** BRISE/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 336 |
| net_profit_factor | 0.3013 |
| net_win_rate | 0.2976 |
| gross_profit_factor | 0.4266 |
| gross_win_rate | 0.2976 |
| sharpe_ratio | -8.7414 |
| sortino_ratio | -3.0784 |
| max_drawdown | 0.8680 |
| cagr | -0.7666 |
| net_avg_win | 37.2382 |
| net_avg_loss | -52.3754 |
| avg_hold_time_bars | 12.3452 |
| exposure | 0.3457 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

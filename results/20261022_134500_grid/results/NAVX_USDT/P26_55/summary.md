# EMA Hourly Continuation — NAVX/USDT P26_55

**Symbol:** NAVX/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 509 |
| net_profit_factor | 0.3467 |
| net_win_rate | 0.3654 |
| gross_profit_factor | 0.6083 |
| gross_win_rate | 0.3811 |
| sharpe_ratio | -9.7213 |
| sortino_ratio | -4.2258 |
| max_drawdown | 0.9436 |
| cagr | -0.8718 |
| net_avg_win | 26.8215 |
| net_avg_loss | -44.5473 |
| avg_hold_time_bars | 5.2534 |
| exposure | 0.2228 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

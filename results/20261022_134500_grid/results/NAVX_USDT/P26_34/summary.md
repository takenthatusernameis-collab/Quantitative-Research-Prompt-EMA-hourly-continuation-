# EMA Hourly Continuation — NAVX/USDT P26_34

**Symbol:** NAVX/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 590 |
| net_profit_factor | 0.2180 |
| net_win_rate | 0.2949 |
| gross_profit_factor | 0.4897 |
| gross_win_rate | 0.3254 |
| sharpe_ratio | -14.5466 |
| sortino_ratio | -6.9147 |
| max_drawdown | 0.9925 |
| cagr | -0.9720 |
| net_avg_win | 15.9056 |
| net_avg_loss | -30.5118 |
| avg_hold_time_bars | 3.1424 |
| exposure | 0.1545 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

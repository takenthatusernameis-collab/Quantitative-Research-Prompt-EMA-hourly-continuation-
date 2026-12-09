# EMA Hourly Continuation — NAVX/USDT P12_26

**Symbol:** NAVX/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 774 |
| net_profit_factor | 0.3593 |
| net_win_rate | 0.3333 |
| gross_profit_factor | 0.6798 |
| gross_win_rate | 0.3527 |
| sharpe_ratio | -14.1295 |
| sortino_ratio | -7.5531 |
| max_drawdown | 0.9945 |
| cagr | -0.9775 |
| net_avg_win | 21.6117 |
| net_avg_loss | -30.0787 |
| avg_hold_time_bars | 3.8204 |
| exposure | 0.2464 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

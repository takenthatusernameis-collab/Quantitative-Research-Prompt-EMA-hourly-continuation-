# EMA Hourly Continuation — NAVX/USDT P21_200

**Symbol:** NAVX/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 230 |
| net_profit_factor | 0.5625 |
| net_win_rate | 0.4391 |
| gross_profit_factor | 0.7759 |
| gross_win_rate | 0.4435 |
| sharpe_ratio | -3.5491 |
| sortino_ratio | -1.0265 |
| max_drawdown | 0.5160 |
| cagr | -0.3815 |
| net_avg_win | 61.3868 |
| net_avg_loss | -85.4413 |
| avg_hold_time_bars | 32.2696 |
| exposure | 0.6185 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

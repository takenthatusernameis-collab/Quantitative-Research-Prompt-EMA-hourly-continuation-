# EMA Hourly Continuation — NAVX/USDT P50_144

**Symbol:** NAVX/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.3980 |
| net_win_rate | 0.3880 |
| gross_profit_factor | 0.6138 |
| gross_win_rate | 0.3880 |
| sharpe_ratio | -6.5069 |
| sortino_ratio | -2.2058 |
| max_drawdown | 0.7834 |
| cagr | -0.6566 |
| net_avg_win | 41.3146 |
| net_avg_loss | -65.8174 |
| avg_hold_time_bars | 12.1483 |
| exposure | 0.3209 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

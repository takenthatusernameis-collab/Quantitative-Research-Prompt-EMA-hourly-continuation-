# EMA Hourly Continuation — NAVX/USDT P50_200

**Symbol:** NAVX/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.4297 |
| net_win_rate | 0.4023 |
| gross_profit_factor | 0.6663 |
| gross_win_rate | 0.4060 |
| sharpe_ratio | -5.5102 |
| sortino_ratio | -1.7026 |
| max_drawdown | 0.7073 |
| cagr | -0.5647 |
| net_avg_win | 47.8802 |
| net_avg_loss | -74.9828 |
| avg_hold_time_bars | 17.9887 |
| exposure | 0.3987 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — WELL/USDT P12_34

**Symbol:** WELL/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 589 |
| net_profit_factor | 0.4711 |
| net_win_rate | 0.4346 |
| gross_profit_factor | 0.8752 |
| gross_win_rate | 0.4584 |
| sharpe_ratio | -7.7696 |
| sortino_ratio | -3.6114 |
| max_drawdown | 0.9089 |
| cagr | -0.8245 |
| net_avg_win | 31.5845 |
| net_avg_loss | -51.5418 |
| avg_hold_time_bars | 5.9236 |
| exposure | 0.2908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

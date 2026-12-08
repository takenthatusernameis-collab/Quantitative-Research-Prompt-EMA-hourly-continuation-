# EMA Hourly Continuation — ORDER/USDT P8_21

**Symbol:** ORDER/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 807 |
| net_profit_factor | 0.4506 |
| net_win_rate | 0.4325 |
| gross_profit_factor | 0.8350 |
| gross_win_rate | 0.4585 |
| sharpe_ratio | -9.9734 |
| sortino_ratio | -5.4274 |
| max_drawdown | 0.9750 |
| cagr | -0.9302 |
| net_avg_win | 22.8895 |
| net_avg_loss | -38.7071 |
| avg_hold_time_bars | 3.8810 |
| exposure | 0.2610 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

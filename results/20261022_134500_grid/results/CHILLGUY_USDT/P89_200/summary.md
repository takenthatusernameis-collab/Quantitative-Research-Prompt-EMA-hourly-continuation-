# EMA Hourly Continuation — CHILLGUY/USDT P89_200

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 219 |
| net_profit_factor | 0.8094 |
| net_win_rate | 0.5114 |
| gross_profit_factor | 1.0616 |
| gross_win_rate | 0.5160 |
| sharpe_ratio | -1.3150 |
| sortino_ratio | -0.3776 |
| max_drawdown | 0.2366 |
| cagr | -0.1614 |
| net_avg_win | 81.2379 |
| net_avg_loss | -105.0554 |
| avg_hold_time_bars | 13.9726 |
| exposure | 0.2550 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SPX/USDT P34_55

**Symbol:** SPX/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 508 |
| net_profit_factor | 0.4723 |
| net_win_rate | 0.4173 |
| gross_profit_factor | 0.8054 |
| gross_win_rate | 0.4272 |
| sharpe_ratio | -8.2862 |
| sortino_ratio | -3.5389 |
| max_drawdown | 0.9146 |
| cagr | -0.8298 |
| net_avg_win | 38.5567 |
| net_avg_loss | -58.4708 |
| avg_hold_time_bars | 2.9764 |
| exposure | 0.1250 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

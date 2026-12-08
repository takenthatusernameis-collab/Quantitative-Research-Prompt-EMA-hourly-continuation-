# EMA Hourly Continuation — GHX/USDT P26_144

**Symbol:** GHX/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 346 |
| net_profit_factor | 0.2899 |
| net_win_rate | 0.3439 |
| gross_profit_factor | 0.4733 |
| gross_win_rate | 0.3468 |
| sharpe_ratio | -8.1555 |
| sortino_ratio | -2.8945 |
| max_drawdown | 0.8599 |
| cagr | -0.7607 |
| net_avg_win | 29.4623 |
| net_avg_loss | -53.2851 |
| avg_hold_time_bars | 15.2514 |
| exposure | 0.4397 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

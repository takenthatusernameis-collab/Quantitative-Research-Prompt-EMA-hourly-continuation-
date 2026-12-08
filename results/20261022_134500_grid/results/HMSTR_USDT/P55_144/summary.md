# EMA Hourly Continuation — HMSTR/USDT P55_144

**Symbol:** HMSTR/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.5645 |
| net_win_rate | 0.4764 |
| gross_profit_factor | 0.9102 |
| gross_win_rate | 0.4797 |
| sharpe_ratio | -3.9757 |
| sortino_ratio | -1.3027 |
| max_drawdown | 0.6022 |
| cagr | -0.4659 |
| net_avg_win | 52.9907 |
| net_avg_loss | -85.3909 |
| avg_hold_time_bars | 10.4155 |
| exposure | 0.2569 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

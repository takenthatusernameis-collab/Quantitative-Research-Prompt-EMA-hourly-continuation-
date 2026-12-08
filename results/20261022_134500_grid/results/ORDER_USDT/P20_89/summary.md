# EMA Hourly Continuation — ORDER/USDT P20_89

**Symbol:** ORDER/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.6356 |
| net_win_rate | 0.4749 |
| gross_profit_factor | 0.9544 |
| gross_win_rate | 0.4860 |
| sharpe_ratio | -3.7404 |
| sortino_ratio | -1.3573 |
| max_drawdown | 0.5981 |
| cagr | -0.4710 |
| net_avg_win | 59.7043 |
| net_avg_loss | -84.9430 |
| avg_hold_time_bars | 13.3687 |
| exposure | 0.3988 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

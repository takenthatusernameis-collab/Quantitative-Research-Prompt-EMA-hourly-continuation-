# EMA Hourly Continuation — KAIA/USDT P12_89

**Symbol:** KAIA/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 392 |
| net_profit_factor | 0.4882 |
| net_win_rate | 0.4490 |
| gross_profit_factor | 0.9030 |
| gross_win_rate | 0.4719 |
| sharpe_ratio | -5.6337 |
| sortino_ratio | -2.1183 |
| max_drawdown | 0.7639 |
| cagr | -0.6422 |
| net_avg_win | 41.0875 |
| net_avg_loss | -68.5767 |
| avg_hold_time_bars | 17.1071 |
| exposure | 0.5543 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

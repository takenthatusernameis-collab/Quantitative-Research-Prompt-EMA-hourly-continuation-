# EMA Hourly Continuation — COW/USDT P55_100

**Symbol:** COW/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.4719 |
| net_win_rate | 0.4154 |
| gross_profit_factor | 0.8317 |
| gross_win_rate | 0.4421 |
| sharpe_ratio | -5.9423 |
| sortino_ratio | -2.0822 |
| max_drawdown | 0.7443 |
| cagr | -0.6276 |
| net_avg_win | 47.5008 |
| net_avg_loss | -71.5409 |
| avg_hold_time_bars | 5.5875 |
| exposure | 0.1557 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

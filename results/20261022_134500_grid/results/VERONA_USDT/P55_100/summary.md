# EMA Hourly Continuation — VERONA/USDT P55_100

**Symbol:** VERONA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.4735 |
| net_win_rate | 0.4532 |
| gross_profit_factor | 0.8077 |
| gross_win_rate | 0.4569 |
| sharpe_ratio | -4.6351 |
| sortino_ratio | -1.4515 |
| max_drawdown | 0.6250 |
| cagr | -0.4995 |
| net_avg_win | 45.5305 |
| net_avg_loss | -79.6897 |
| avg_hold_time_bars | 7.2097 |
| exposure | 0.1604 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

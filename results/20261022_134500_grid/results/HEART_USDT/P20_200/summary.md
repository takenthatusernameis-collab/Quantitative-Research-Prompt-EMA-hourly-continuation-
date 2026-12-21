# EMA Hourly Continuation — HEART/USDT P20_200

**Symbol:** HEART/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 331 |
| net_profit_factor | 0.6773 |
| net_win_rate | 0.4683 |
| gross_profit_factor | 0.8962 |
| gross_win_rate | 0.4773 |
| sharpe_ratio | -2.1348 |
| sortino_ratio | -0.5467 |
| max_drawdown | 0.5002 |
| cagr | -0.2284 |
| net_avg_win | 64.8140 |
| net_avg_loss | -84.2738 |
| avg_hold_time_bars | 40.9486 |
| exposure | 0.6161 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

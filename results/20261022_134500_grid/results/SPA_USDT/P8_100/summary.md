# EMA Hourly Continuation — SPA/USDT P8_100

**Symbol:** SPA/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 356 |
| net_profit_factor | 0.4876 |
| net_win_rate | 0.4298 |
| gross_profit_factor | 0.7466 |
| gross_win_rate | 0.4326 |
| sharpe_ratio | -5.4695 |
| sortino_ratio | -1.9638 |
| max_drawdown | 0.7348 |
| cagr | -0.6106 |
| net_avg_win | 45.1081 |
| net_avg_loss | -69.7234 |
| avg_hold_time_bars | 20.3624 |
| exposure | 0.6041 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

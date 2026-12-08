# EMA Hourly Continuation — FORT/USDT P34_200

**Symbol:** FORT/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.5355 |
| net_win_rate | 0.4122 |
| gross_profit_factor | 0.7688 |
| gross_win_rate | 0.4189 |
| sharpe_ratio | -4.7964 |
| sortino_ratio | -1.5661 |
| max_drawdown | 0.6621 |
| cagr | -0.5224 |
| net_avg_win | 60.4433 |
| net_avg_loss | -79.1361 |
| avg_hold_time_bars | 16.5845 |
| exposure | 0.4058 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

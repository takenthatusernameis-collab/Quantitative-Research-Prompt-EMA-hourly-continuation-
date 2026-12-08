# EMA Hourly Continuation — BAN/USDT P50_200

**Symbol:** BAN/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.4711 |
| net_win_rate | 0.4385 |
| gross_profit_factor | 0.8082 |
| gross_win_rate | 0.4543 |
| sharpe_ratio | -5.5929 |
| sortino_ratio | -1.8794 |
| max_drawdown | 0.7440 |
| cagr | -0.6081 |
| net_avg_win | 46.3186 |
| net_avg_loss | -76.7807 |
| avg_hold_time_bars | 12.8991 |
| exposure | 0.3407 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

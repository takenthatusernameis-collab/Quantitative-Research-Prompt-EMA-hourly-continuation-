# EMA Hourly Continuation — SPA/USDT P20_200

**Symbol:** SPA/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 271 |
| net_profit_factor | 0.5013 |
| net_win_rate | 0.4465 |
| gross_profit_factor | 0.8009 |
| gross_win_rate | 0.4502 |
| sharpe_ratio | -4.4405 |
| sortino_ratio | -1.3858 |
| max_drawdown | 0.6470 |
| cagr | -0.4898 |
| net_avg_win | 50.0258 |
| net_avg_loss | -80.5004 |
| avg_hold_time_bars | 25.9705 |
| exposure | 0.5865 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

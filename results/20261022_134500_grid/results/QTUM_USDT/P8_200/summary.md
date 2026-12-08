# EMA Hourly Continuation — QTUM/USDT P8_200

**Symbol:** QTUM/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 99 |
| net_profit_factor | 0.8930 |
| net_win_rate | 0.5354 |
| gross_profit_factor | 1.2057 |
| gross_win_rate | 0.5455 |
| sharpe_ratio | -0.4427 |
| sortino_ratio | -0.0838 |
| max_drawdown | 0.1574 |
| cagr | -0.0418 |
| net_avg_win | 89.4647 |
| net_avg_loss | -115.4331 |
| avg_hold_time_bars | 106.4444 |
| exposure | 0.8782 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

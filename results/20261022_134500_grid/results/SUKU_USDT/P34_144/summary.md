# EMA Hourly Continuation — SUKU/USDT P34_144

**Symbol:** SUKU/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 553 |
| net_profit_factor | 0.5969 |
| net_win_rate | 0.4358 |
| gross_profit_factor | 0.8862 |
| gross_win_rate | 0.4412 |
| sharpe_ratio | -4.6194 |
| sortino_ratio | -1.5232 |
| max_drawdown | 0.8427 |
| cagr | -0.5193 |
| net_avg_win | 51.6791 |
| net_avg_loss | -66.8786 |
| avg_hold_time_bars | 14.3472 |
| exposure | 0.3606 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

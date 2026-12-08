# EMA Hourly Continuation — WOD/USDT P100_200

**Symbol:** WOD/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 210 |
| net_profit_factor | 0.5318 |
| net_win_rate | 0.4429 |
| gross_profit_factor | 0.8384 |
| gross_win_rate | 0.4524 |
| sharpe_ratio | -3.5267 |
| sortino_ratio | -0.9628 |
| max_drawdown | 0.4744 |
| cagr | -0.3709 |
| net_avg_win | 57.4040 |
| net_avg_loss | -85.8002 |
| avg_hold_time_bars | 12.3429 |
| exposure | 0.2160 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

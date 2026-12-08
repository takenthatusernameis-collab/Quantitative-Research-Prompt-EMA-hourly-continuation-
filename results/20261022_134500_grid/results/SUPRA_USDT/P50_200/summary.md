# EMA Hourly Continuation — SUPRA/USDT P50_200

**Symbol:** SUPRA/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.5871 |
| net_win_rate | 0.4137 |
| gross_profit_factor | 0.7892 |
| gross_win_rate | 0.4202 |
| sharpe_ratio | -4.4234 |
| sortino_ratio | -1.4713 |
| max_drawdown | 0.6324 |
| cagr | -0.5005 |
| net_avg_win | 68.7128 |
| net_avg_loss | -82.5699 |
| avg_hold_time_bars | 14.5244 |
| exposure | 0.3716 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

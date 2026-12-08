# EMA Hourly Continuation — SUPRA/USDT P8_200

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.6683 |
| net_win_rate | 0.4548 |
| gross_profit_factor | 0.8621 |
| gross_win_rate | 0.4575 |
| sharpe_ratio | -3.3560 |
| sortino_ratio | -1.2253 |
| max_drawdown | 0.5529 |
| cagr | -0.4358 |
| net_avg_win | 65.9492 |
| net_avg_loss | -82.3202 |
| avg_hold_time_bars | 23.0904 |
| exposure | 0.7023 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

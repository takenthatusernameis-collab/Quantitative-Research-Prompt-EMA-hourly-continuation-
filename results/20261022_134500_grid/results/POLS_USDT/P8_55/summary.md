# EMA Hourly Continuation — POLS/USDT P8_55

**Symbol:** POLS/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 684 |
| net_profit_factor | 0.3586 |
| net_win_rate | 0.3436 |
| gross_profit_factor | 0.5979 |
| gross_win_rate | 0.3553 |
| sharpe_ratio | -11.3991 |
| sortino_ratio | -5.6888 |
| max_drawdown | 0.9778 |
| cagr | -0.9360 |
| net_avg_win | 23.2350 |
| net_avg_loss | -33.9166 |
| avg_hold_time_bars | 8.9766 |
| exposure | 0.5117 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

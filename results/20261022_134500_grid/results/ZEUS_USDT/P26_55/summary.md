# EMA Hourly Continuation — ZEUS/USDT P26_55

**Symbol:** ZEUS/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 710 |
| net_profit_factor | 0.5001 |
| net_win_rate | 0.3563 |
| gross_profit_factor | 0.7999 |
| gross_win_rate | 0.3676 |
| sharpe_ratio | -11.3649 |
| sortino_ratio | -5.7935 |
| max_drawdown | 0.9797 |
| cagr | -0.9409 |
| net_avg_win | 38.7248 |
| net_avg_loss | -42.8658 |
| avg_hold_time_bars | 3.0014 |
| exposure | 0.1776 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

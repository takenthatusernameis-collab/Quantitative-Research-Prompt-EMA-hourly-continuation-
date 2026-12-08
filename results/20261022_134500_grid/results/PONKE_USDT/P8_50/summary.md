# EMA Hourly Continuation — PONKE/USDT P8_50

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 750 |
| net_profit_factor | 0.4784 |
| net_win_rate | 0.3773 |
| gross_profit_factor | 0.7502 |
| gross_win_rate | 0.3853 |
| sharpe_ratio | -10.3988 |
| sortino_ratio | -5.3656 |
| max_drawdown | 0.9748 |
| cagr | -0.9275 |
| net_avg_win | 31.5485 |
| net_avg_loss | -39.9598 |
| avg_hold_time_bars | 7.2027 |
| exposure | 0.4465 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

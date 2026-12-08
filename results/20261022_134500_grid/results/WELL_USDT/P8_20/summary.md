# EMA Hourly Continuation — WELL/USDT P8_20

**Symbol:** WELL/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 798 |
| net_profit_factor | 0.3591 |
| net_win_rate | 0.3947 |
| gross_profit_factor | 0.7674 |
| gross_win_rate | 0.4248 |
| sharpe_ratio | -12.0989 |
| sortino_ratio | -6.5158 |
| max_drawdown | 0.9894 |
| cagr | -0.9636 |
| net_avg_win | 17.5945 |
| net_avg_loss | -31.9570 |
| avg_hold_time_bars | 4.2607 |
| exposure | 0.2833 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PRCL/USDT P8_34

**Symbol:** PRCL/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 828 |
| net_profit_factor | 0.4885 |
| net_win_rate | 0.3937 |
| gross_profit_factor | 0.7784 |
| gross_win_rate | 0.4130 |
| sharpe_ratio | -10.3354 |
| sortino_ratio | -5.6541 |
| max_drawdown | 0.9769 |
| cagr | -0.9335 |
| net_avg_win | 28.6013 |
| net_avg_loss | -38.0224 |
| avg_hold_time_bars | 4.9082 |
| exposure | 0.3359 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

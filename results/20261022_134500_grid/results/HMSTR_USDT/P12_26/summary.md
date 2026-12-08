# EMA Hourly Continuation — HMSTR/USDT P12_26

**Symbol:** HMSTR/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 837 |
| net_profit_factor | 0.2944 |
| net_win_rate | 0.3763 |
| gross_profit_factor | 0.6751 |
| gross_win_rate | 0.3990 |
| sharpe_ratio | -14.2075 |
| sortino_ratio | -7.9138 |
| max_drawdown | 0.9965 |
| cagr | -0.9835 |
| net_avg_win | 13.1993 |
| net_avg_loss | -27.0528 |
| avg_hold_time_bars | 2.8327 |
| exposure | 0.1976 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ZEUS/USDT P89_200

**Symbol:** ZEUS/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.4804 |
| net_win_rate | 0.3722 |
| gross_profit_factor | 0.6909 |
| gross_win_rate | 0.3754 |
| sharpe_ratio | -6.5628 |
| sortino_ratio | -2.2251 |
| max_drawdown | 0.7761 |
| cagr | -0.6604 |
| net_avg_win | 60.4958 |
| net_avg_loss | -74.6768 |
| avg_hold_time_bars | 10.4069 |
| exposure | 0.2749 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

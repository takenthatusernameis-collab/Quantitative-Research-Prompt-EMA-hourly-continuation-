# EMA Hourly Continuation — BANANA/USDT P55_144

**Symbol:** BANANA/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.6335 |
| net_win_rate | 0.4885 |
| gross_profit_factor | 1.0132 |
| gross_win_rate | 0.5038 |
| sharpe_ratio | -3.0918 |
| sortino_ratio | -0.9510 |
| max_drawdown | 0.4826 |
| cagr | -0.3644 |
| net_avg_win | 62.8173 |
| net_avg_loss | -94.7155 |
| avg_hold_time_bars | 13.8664 |
| exposure | 0.3003 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

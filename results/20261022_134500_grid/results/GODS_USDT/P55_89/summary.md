# EMA Hourly Continuation — GODS/USDT P55_89

**Symbol:** GODS/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 282 |
| net_profit_factor | 0.3575 |
| net_win_rate | 0.4220 |
| gross_profit_factor | 0.8227 |
| gross_win_rate | 0.4610 |
| sharpe_ratio | -6.6784 |
| sortino_ratio | -2.1319 |
| max_drawdown | 0.7788 |
| cagr | -0.6675 |
| net_avg_win | 36.4045 |
| net_avg_loss | -74.3520 |
| avg_hold_time_bars | 6.1099 |
| exposure | 0.1436 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

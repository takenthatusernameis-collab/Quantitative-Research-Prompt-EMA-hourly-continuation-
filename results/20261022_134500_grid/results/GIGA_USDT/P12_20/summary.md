# EMA Hourly Continuation — GIGA/USDT P12_20

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 841 |
| net_profit_factor | 0.4032 |
| net_win_rate | 0.3983 |
| gross_profit_factor | 0.8401 |
| gross_win_rate | 0.4221 |
| sharpe_ratio | -12.1346 |
| sortino_ratio | -6.7475 |
| max_drawdown | 0.9901 |
| cagr | -0.9644 |
| net_avg_win | 19.9687 |
| net_avg_loss | -32.7859 |
| avg_hold_time_bars | 2.6029 |
| exposure | 0.1809 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GIGA/USDT P55_89

**Symbol:** GIGA/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 367 |
| net_profit_factor | 0.4011 |
| net_win_rate | 0.3706 |
| gross_profit_factor | 0.6631 |
| gross_win_rate | 0.3760 |
| sharpe_ratio | -7.8775 |
| sortino_ratio | -2.8729 |
| max_drawdown | 0.8586 |
| cagr | -0.7562 |
| net_avg_win | 42.2255 |
| net_avg_loss | -61.9858 |
| avg_hold_time_bars | 4.6649 |
| exposure | 0.1415 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

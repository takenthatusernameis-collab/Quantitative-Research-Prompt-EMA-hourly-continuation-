# EMA Hourly Continuation — C98/USDT P26_89

**Symbol:** C98/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.4943 |
| net_win_rate | 0.4392 |
| gross_profit_factor | 0.7992 |
| gross_win_rate | 0.4558 |
| sharpe_ratio | -5.2799 |
| sortino_ratio | -1.8971 |
| max_drawdown | 0.7306 |
| cagr | -0.6057 |
| net_avg_win | 44.2936 |
| net_avg_loss | -70.1872 |
| avg_hold_time_bars | 12.4448 |
| exposure | 0.3754 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

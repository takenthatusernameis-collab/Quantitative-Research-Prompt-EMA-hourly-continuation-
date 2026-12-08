# EMA Hourly Continuation — TLM/USDT P21_144

**Symbol:** TLM/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 354 |
| net_profit_factor | 0.5194 |
| net_win_rate | 0.4379 |
| gross_profit_factor | 0.7835 |
| gross_win_rate | 0.4492 |
| sharpe_ratio | -4.8880 |
| sortino_ratio | -1.7365 |
| max_drawdown | 0.6966 |
| cagr | -0.5671 |
| net_avg_win | 47.7862 |
| net_avg_loss | -71.6616 |
| avg_hold_time_bars | 15.4548 |
| exposure | 0.4522 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

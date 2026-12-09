# EMA Hourly Continuation — ALEPH/USDT P21_144

**Symbol:** ALEPH/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.5212 |
| net_win_rate | 0.4542 |
| gross_profit_factor | 0.8339 |
| gross_win_rate | 0.4641 |
| sharpe_ratio | -4.4918 |
| sortino_ratio | -1.4608 |
| max_drawdown | 0.6446 |
| cagr | -0.5193 |
| net_avg_win | 49.6057 |
| net_avg_loss | -79.2152 |
| avg_hold_time_bars | 15.8856 |
| exposure | 0.4051 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

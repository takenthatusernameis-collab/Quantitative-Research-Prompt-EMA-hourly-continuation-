# EMA Hourly Continuation — DMTR/USDT P26_200

**Symbol:** DMTR/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 221 |
| net_profit_factor | 0.7369 |
| net_win_rate | 0.5023 |
| gross_profit_factor | 0.9779 |
| gross_win_rate | 0.5023 |
| sharpe_ratio | -1.7429 |
| sortino_ratio | -0.4998 |
| max_drawdown | 0.3301 |
| cagr | -0.2069 |
| net_avg_win | 68.6311 |
| net_avg_loss | -93.9872 |
| avg_hold_time_bars | 25.2670 |
| exposure | 0.4653 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — FORT/USDT P12_200

**Symbol:** FORT/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.4879 |
| net_win_rate | 0.4143 |
| gross_profit_factor | 0.7224 |
| gross_win_rate | 0.4229 |
| sharpe_ratio | -5.3329 |
| sortino_ratio | -1.8843 |
| max_drawdown | 0.7141 |
| cagr | -0.5935 |
| net_avg_win | 46.7590 |
| net_avg_loss | -67.7813 |
| avg_hold_time_bars | 19.1771 |
| exposure | 0.5548 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

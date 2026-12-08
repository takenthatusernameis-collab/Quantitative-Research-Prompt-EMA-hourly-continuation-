# EMA Hourly Continuation — HMSTR/USDT P50_89

**Symbol:** HMSTR/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 406 |
| net_profit_factor | 0.4403 |
| net_win_rate | 0.4606 |
| gross_profit_factor | 0.8830 |
| gross_win_rate | 0.4680 |
| sharpe_ratio | -6.8139 |
| sortino_ratio | -2.6017 |
| max_drawdown | 0.8468 |
| cagr | -0.7332 |
| net_avg_win | 35.1810 |
| net_avg_loss | -68.2277 |
| avg_hold_time_bars | 4.2044 |
| exposure | 0.1422 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

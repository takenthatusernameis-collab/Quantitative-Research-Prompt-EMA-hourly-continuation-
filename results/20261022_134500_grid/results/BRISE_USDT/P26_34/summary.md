# EMA Hourly Continuation — BRISE/USDT P26_34

**Symbol:** BRISE/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 552 |
| net_profit_factor | 0.1854 |
| net_win_rate | 0.2246 |
| gross_profit_factor | 0.3857 |
| gross_win_rate | 0.2283 |
| sharpe_ratio | -15.6625 |
| sortino_ratio | -7.3137 |
| max_drawdown | 0.9914 |
| cagr | -0.9690 |
| net_avg_win | 18.2015 |
| net_avg_loss | -28.4376 |
| avg_hold_time_bars | 2.1594 |
| exposure | 0.0993 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

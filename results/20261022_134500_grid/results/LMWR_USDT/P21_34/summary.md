# EMA Hourly Continuation — LMWR/USDT P21_34

**Symbol:** LMWR/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 692 |
| net_profit_factor | 0.2641 |
| net_win_rate | 0.3642 |
| gross_profit_factor | 0.6672 |
| gross_win_rate | 0.4032 |
| sharpe_ratio | -13.5485 |
| sortino_ratio | -6.9064 |
| max_drawdown | 0.9927 |
| cagr | -0.9724 |
| net_avg_win | 14.1399 |
| net_avg_loss | -30.6590 |
| avg_hold_time_bars | 3.4783 |
| exposure | 0.2006 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

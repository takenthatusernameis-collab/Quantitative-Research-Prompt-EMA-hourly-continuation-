# EMA Hourly Continuation — POND/USDT P21_34

**Symbol:** POND/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 665 |
| net_profit_factor | 0.2614 |
| net_win_rate | 0.3398 |
| gross_profit_factor | 0.6846 |
| gross_win_rate | 0.3639 |
| sharpe_ratio | -13.4901 |
| sortino_ratio | -6.6907 |
| max_drawdown | 0.9910 |
| cagr | -0.9677 |
| net_avg_win | 15.5185 |
| net_avg_loss | -30.5616 |
| avg_hold_time_bars | 3.3053 |
| exposure | 0.1832 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

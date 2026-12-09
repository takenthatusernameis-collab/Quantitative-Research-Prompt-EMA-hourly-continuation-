# EMA Hourly Continuation — ALEPH/USDT P21_34

**Symbol:** ALEPH/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 469 |
| net_profit_factor | 0.2331 |
| net_win_rate | 0.3710 |
| gross_profit_factor | 0.5726 |
| gross_win_rate | 0.4051 |
| sharpe_ratio | -11.0556 |
| sortino_ratio | -4.6442 |
| max_drawdown | 0.9646 |
| cagr | -0.9114 |
| net_avg_win | 16.8393 |
| net_avg_loss | -42.6045 |
| avg_hold_time_bars | 3.6844 |
| exposure | 0.1440 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

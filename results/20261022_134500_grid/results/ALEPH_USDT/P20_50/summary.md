# EMA Hourly Continuation — ALEPH/USDT P20_50

**Symbol:** ALEPH/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 425 |
| net_profit_factor | 0.3252 |
| net_win_rate | 0.3812 |
| gross_profit_factor | 0.6153 |
| gross_win_rate | 0.4094 |
| sharpe_ratio | -8.7223 |
| sortino_ratio | -3.4207 |
| max_drawdown | 0.9082 |
| cagr | -0.8219 |
| net_avg_win | 26.9545 |
| net_avg_loss | -51.0491 |
| avg_hold_time_bars | 5.8635 |
| exposure | 0.2077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

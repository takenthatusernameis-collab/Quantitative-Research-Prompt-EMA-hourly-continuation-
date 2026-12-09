# EMA Hourly Continuation — MAPO/USDT P8_20

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 506 |
| net_profit_factor | 0.1193 |
| net_win_rate | 0.2609 |
| gross_profit_factor | 0.8045 |
| gross_win_rate | 0.3577 |
| sharpe_ratio | -16.9420 |
| sortino_ratio | -8.1809 |
| max_drawdown | 0.9982 |
| cagr | -0.9898 |
| net_avg_win | 10.2415 |
| net_avg_loss | -30.3027 |
| avg_hold_time_bars | 12.7213 |
| exposure | 0.5364 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

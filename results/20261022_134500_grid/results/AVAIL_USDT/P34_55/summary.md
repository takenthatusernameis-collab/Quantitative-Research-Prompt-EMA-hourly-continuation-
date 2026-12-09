# EMA Hourly Continuation — AVAIL/USDT P34_55

**Symbol:** AVAIL/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 486 |
| net_profit_factor | 0.2613 |
| net_win_rate | 0.3560 |
| gross_profit_factor | 0.6310 |
| gross_win_rate | 0.3868 |
| sharpe_ratio | -11.5851 |
| sortino_ratio | -4.9172 |
| max_drawdown | 0.9723 |
| cagr | -0.9270 |
| net_avg_win | 19.8816 |
| net_avg_loss | -42.0519 |
| avg_hold_time_bars | 4.2346 |
| exposure | 0.1715 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

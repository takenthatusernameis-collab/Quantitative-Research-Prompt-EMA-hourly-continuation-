# EMA Hourly Continuation — TOSHI/USDT P12_21

**Symbol:** TOSHI/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 816 |
| net_profit_factor | 0.3582 |
| net_win_rate | 0.3971 |
| gross_profit_factor | 0.7647 |
| gross_win_rate | 0.4400 |
| sharpe_ratio | -12.9650 |
| sortino_ratio | -7.0506 |
| max_drawdown | 0.9935 |
| cagr | -0.9735 |
| net_avg_win | 17.1116 |
| net_avg_loss | -31.4588 |
| avg_hold_time_bars | 2.5368 |
| exposure | 0.1711 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

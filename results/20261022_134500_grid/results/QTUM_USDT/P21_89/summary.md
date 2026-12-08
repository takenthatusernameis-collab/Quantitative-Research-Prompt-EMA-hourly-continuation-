# EMA Hourly Continuation — QTUM/USDT P21_89

**Symbol:** QTUM/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.5125 |
| net_win_rate | 0.4422 |
| gross_profit_factor | 0.8992 |
| gross_win_rate | 0.4592 |
| sharpe_ratio | -5.0028 |
| sortino_ratio | -1.6298 |
| max_drawdown | 0.6832 |
| cagr | -0.5516 |
| net_avg_win | 53.9129 |
| net_avg_loss | -83.3879 |
| avg_hold_time_bars | 18.4252 |
| exposure | 0.4514 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — QTUM/USDT P20_26

**Symbol:** QTUM/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 501 |
| net_profit_factor | 0.3030 |
| net_win_rate | 0.3613 |
| gross_profit_factor | 0.8997 |
| gross_win_rate | 0.4411 |
| sharpe_ratio | -11.9733 |
| sortino_ratio | -5.2742 |
| max_drawdown | 0.9769 |
| cagr | -0.9352 |
| net_avg_win | 23.4576 |
| net_avg_loss | -43.7827 |
| avg_hold_time_bars | 4.8164 |
| exposure | 0.2011 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

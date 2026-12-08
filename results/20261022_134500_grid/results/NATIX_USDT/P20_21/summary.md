# EMA Hourly Continuation — NATIX/USDT P20_21

**Symbol:** NATIX/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 609 |
| net_profit_factor | 0.0758 |
| net_win_rate | 0.2250 |
| gross_profit_factor | 0.5536 |
| gross_win_rate | 0.2759 |
| sharpe_ratio | -19.0543 |
| sortino_ratio | -9.8734 |
| max_drawdown | 0.9996 |
| cagr | -0.9966 |
| net_avg_win | 5.9852 |
| net_avg_loss | -22.9150 |
| avg_hold_time_bars | 2.2479 |
| exposure | 0.1141 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

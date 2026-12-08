# EMA Hourly Continuation — NPC/USDT P89_200

**Symbol:** NPC/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 216 |
| net_profit_factor | 0.5747 |
| net_win_rate | 0.4722 |
| gross_profit_factor | 0.8501 |
| gross_win_rate | 0.4722 |
| sharpe_ratio | -3.0790 |
| sortino_ratio | -0.8496 |
| max_drawdown | 0.4611 |
| cagr | -0.3438 |
| net_avg_win | 58.0719 |
| net_avg_loss | -90.4149 |
| avg_hold_time_bars | 9.3611 |
| exposure | 0.1685 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

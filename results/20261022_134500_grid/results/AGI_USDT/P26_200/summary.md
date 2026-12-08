# EMA Hourly Continuation — AGI/USDT P26_200

**Symbol:** AGI/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 199 |
| net_profit_factor | 0.6194 |
| net_win_rate | 0.4623 |
| gross_profit_factor | 0.8851 |
| gross_win_rate | 0.4724 |
| sharpe_ratio | -2.6336 |
| sortino_ratio | -0.7037 |
| max_drawdown | 0.3820 |
| cagr | -0.2868 |
| net_avg_win | 65.5624 |
| net_avg_loss | -91.0097 |
| avg_hold_time_bars | 36.2362 |
| exposure | 0.6009 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

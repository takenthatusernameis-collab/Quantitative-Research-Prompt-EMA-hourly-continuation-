# EMA Hourly Continuation — DYM/USDT P34_89

**Symbol:** DYM/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 347 |
| net_profit_factor | 0.7377 |
| net_win_rate | 0.5245 |
| gross_profit_factor | 1.1802 |
| gross_win_rate | 0.5389 |
| sharpe_ratio | -2.4246 |
| sortino_ratio | -0.8624 |
| max_drawdown | 0.4458 |
| cagr | -0.3412 |
| net_avg_win | 67.2698 |
| net_avg_loss | -100.5880 |
| avg_hold_time_bars | 8.9193 |
| exposure | 0.2579 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

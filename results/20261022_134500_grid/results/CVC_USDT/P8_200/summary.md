# EMA Hourly Continuation — CVC/USDT P8_200

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 189 |
| net_profit_factor | 0.7031 |
| net_win_rate | 0.4868 |
| gross_profit_factor | 0.9244 |
| gross_win_rate | 0.4868 |
| sharpe_ratio | -1.8231 |
| sortino_ratio | -0.4793 |
| max_drawdown | 0.3251 |
| cagr | -0.2022 |
| net_avg_win | 68.4932 |
| net_avg_loss | -92.3932 |
| avg_hold_time_bars | 48.0794 |
| exposure | 0.7572 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

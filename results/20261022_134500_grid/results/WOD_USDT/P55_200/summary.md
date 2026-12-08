# EMA Hourly Continuation — WOD/USDT P55_200

**Symbol:** WOD/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 199 |
| net_profit_factor | 0.6592 |
| net_win_rate | 0.4724 |
| gross_profit_factor | 0.8973 |
| gross_win_rate | 0.4724 |
| sharpe_ratio | -2.3647 |
| sortino_ratio | -0.6330 |
| max_drawdown | 0.3510 |
| cagr | -0.2578 |
| net_avg_win | 68.9845 |
| net_avg_loss | -93.6902 |
| avg_hold_time_bars | 24.2261 |
| exposure | 0.4017 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

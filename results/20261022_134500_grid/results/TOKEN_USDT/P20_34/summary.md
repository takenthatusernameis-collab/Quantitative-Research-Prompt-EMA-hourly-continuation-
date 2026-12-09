# EMA Hourly Continuation — TOKEN/USDT P20_34

**Symbol:** TOKEN/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 615 |
| net_profit_factor | 0.3481 |
| net_win_rate | 0.4114 |
| gross_profit_factor | 0.7489 |
| gross_win_rate | 0.4325 |
| sharpe_ratio | -10.9331 |
| sortino_ratio | -5.2156 |
| max_drawdown | 0.9741 |
| cagr | -0.9302 |
| net_avg_win | 20.5515 |
| net_avg_loss | -41.2678 |
| avg_hold_time_bars | 3.1041 |
| exposure | 0.1591 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

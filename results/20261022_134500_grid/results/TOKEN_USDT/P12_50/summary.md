# EMA Hourly Continuation — TOKEN/USDT P12_50

**Symbol:** TOKEN/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 545 |
| net_profit_factor | 0.4620 |
| net_win_rate | 0.4312 |
| gross_profit_factor | 0.8057 |
| gross_win_rate | 0.4404 |
| sharpe_ratio | -7.8501 |
| sortino_ratio | -3.4948 |
| max_drawdown | 0.9048 |
| cagr | -0.8200 |
| net_avg_win | 33.0557 |
| net_avg_loss | -54.2366 |
| avg_hold_time_bars | 8.0422 |
| exposure | 0.3653 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

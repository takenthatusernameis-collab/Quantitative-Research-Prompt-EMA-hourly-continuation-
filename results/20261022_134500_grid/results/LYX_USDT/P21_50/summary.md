# EMA Hourly Continuation — LYX/USDT P21_50

**Symbol:** LYX/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 659 |
| net_profit_factor | 0.3520 |
| net_win_rate | 0.3445 |
| gross_profit_factor | 0.5584 |
| gross_win_rate | 0.3612 |
| sharpe_ratio | -11.3106 |
| sortino_ratio | -5.5347 |
| max_drawdown | 0.9772 |
| cagr | -0.9347 |
| net_avg_win | 23.3591 |
| net_avg_loss | -34.8715 |
| avg_hold_time_bars | 4.5235 |
| exposure | 0.2484 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SPA/USDT P21_50

**Symbol:** SPA/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 494 |
| net_profit_factor | 0.3313 |
| net_win_rate | 0.3907 |
| gross_profit_factor | 0.7055 |
| gross_win_rate | 0.4150 |
| sharpe_ratio | -9.4852 |
| sortino_ratio | -4.0662 |
| max_drawdown | 0.9370 |
| cagr | -0.8635 |
| net_avg_win | 23.9921 |
| net_avg_loss | -46.4342 |
| avg_hold_time_bars | 5.9312 |
| exposure | 0.2442 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

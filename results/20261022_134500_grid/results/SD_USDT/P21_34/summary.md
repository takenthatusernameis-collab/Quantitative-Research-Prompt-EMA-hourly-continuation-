# EMA Hourly Continuation — SD/USDT P21_34

**Symbol:** SD/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 562 |
| net_profit_factor | 0.2837 |
| net_win_rate | 0.3541 |
| gross_profit_factor | 0.6743 |
| gross_win_rate | 0.3790 |
| sharpe_ratio | -12.3234 |
| sortino_ratio | -5.5958 |
| max_drawdown | 0.9836 |
| cagr | -0.9481 |
| net_avg_win | 19.5696 |
| net_avg_loss | -37.8127 |
| avg_hold_time_bars | 3.9982 |
| exposure | 0.1857 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

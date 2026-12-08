# EMA Hourly Continuation — AGI/USDT P8_20

**Symbol:** AGI/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 729 |
| net_profit_factor | 0.3598 |
| net_win_rate | 0.4499 |
| gross_profit_factor | 0.9202 |
| gross_win_rate | 0.4774 |
| sharpe_ratio | -9.2557 |
| sortino_ratio | -4.7795 |
| max_drawdown | 0.9603 |
| cagr | -0.9040 |
| net_avg_win | 16.4429 |
| net_avg_loss | -37.3812 |
| avg_hold_time_bars | 4.4719 |
| exposure | 0.2717 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

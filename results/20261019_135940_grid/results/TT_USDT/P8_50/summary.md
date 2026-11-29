# EMA Hourly Continuation — TT/USDT P8_50

**Symbol:** TT/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1175 |
| net_profit_factor | 0.4232 |
| net_win_rate | 0.3379 |
| gross_profit_factor | 0.7355 |
| gross_win_rate | 0.3506 |
| sharpe_ratio | -11.5021 |
| sortino_ratio | -5.5543 |
| max_drawdown | 0.9989 |
| cagr | -0.9326 |
| net_avg_win | 18.4636 |
| net_avg_loss | -22.2609 |
| avg_hold_time_bars | 9.5719 |
| exposure | 0.5089 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

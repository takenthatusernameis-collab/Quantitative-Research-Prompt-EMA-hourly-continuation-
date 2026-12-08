# EMA Hourly Continuation — ACT/USDT P20_50

**Symbol:** ACT/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 430 |
| net_profit_factor | 0.5442 |
| net_win_rate | 0.4372 |
| gross_profit_factor | 0.8142 |
| gross_win_rate | 0.4372 |
| sharpe_ratio | -5.7040 |
| sortino_ratio | -2.2583 |
| max_drawdown | 0.7865 |
| cagr | -0.6557 |
| net_avg_win | 48.7718 |
| net_avg_loss | -69.6204 |
| avg_hold_time_bars | 7.4256 |
| exposure | 0.2661 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GAS/USDT P144_200

**Symbol:** GAS/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 250 |
| net_profit_factor | 0.3156 |
| net_win_rate | 0.4120 |
| gross_profit_factor | 0.8498 |
| gross_win_rate | 0.4680 |
| sharpe_ratio | -6.8769 |
| sortino_ratio | -2.1349 |
| max_drawdown | 0.7603 |
| cagr | -0.6475 |
| net_avg_win | 34.0438 |
| net_avg_loss | -75.5750 |
| avg_hold_time_bars | 4.6920 |
| exposure | 0.0978 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

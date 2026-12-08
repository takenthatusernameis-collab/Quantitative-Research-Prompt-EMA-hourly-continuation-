# EMA Hourly Continuation — GAS/USDT P20_89

**Symbol:** GAS/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.4749 |
| net_win_rate | 0.4441 |
| gross_profit_factor | 0.8224 |
| gross_win_rate | 0.4553 |
| sharpe_ratio | -5.7973 |
| sortino_ratio | -2.0820 |
| max_drawdown | 0.7640 |
| cagr | -0.6378 |
| net_avg_win | 42.7259 |
| net_avg_loss | -71.8838 |
| avg_hold_time_bars | 15.1145 |
| exposure | 0.4509 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

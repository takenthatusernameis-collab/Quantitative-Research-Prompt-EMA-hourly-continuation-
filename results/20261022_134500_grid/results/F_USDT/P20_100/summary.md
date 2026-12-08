# EMA Hourly Continuation — F/USDT P20_100

**Symbol:** F/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.6040 |
| net_win_rate | 0.4684 |
| gross_profit_factor | 0.9551 |
| gross_win_rate | 0.4785 |
| sharpe_ratio | -4.6232 |
| sortino_ratio | -1.7470 |
| max_drawdown | 0.6910 |
| cagr | -0.5668 |
| net_avg_win | 56.2370 |
| net_avg_loss | -82.0206 |
| avg_hold_time_bars | 13.7089 |
| exposure | 0.4512 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

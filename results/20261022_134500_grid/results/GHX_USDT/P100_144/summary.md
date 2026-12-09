# EMA Hourly Continuation — GHX/USDT P100_144

**Symbol:** GHX/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.1443 |
| net_win_rate | 0.2908 |
| gross_profit_factor | 0.3606 |
| gross_win_rate | 0.3235 |
| sharpe_ratio | -10.5977 |
| sortino_ratio | -3.6329 |
| max_drawdown | 0.9306 |
| cagr | -0.8555 |
| net_avg_win | 17.6034 |
| net_avg_loss | -50.0473 |
| avg_hold_time_bars | 4.3627 |
| exposure | 0.1113 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GHX/USDT P12_144

**Symbol:** GHX/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.3191 |
| net_win_rate | 0.3594 |
| gross_profit_factor | 0.5206 |
| gross_win_rate | 0.3698 |
| sharpe_ratio | -8.0489 |
| sortino_ratio | -2.9988 |
| max_drawdown | 0.8723 |
| cagr | -0.7760 |
| net_avg_win | 29.5860 |
| net_avg_loss | -52.0122 |
| avg_hold_time_bars | 17.3099 |
| exposure | 0.5539 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

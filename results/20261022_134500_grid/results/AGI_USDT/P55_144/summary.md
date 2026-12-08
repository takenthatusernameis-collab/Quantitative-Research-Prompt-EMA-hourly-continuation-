# EMA Hourly Continuation — AGI/USDT P55_144

**Symbol:** AGI/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 214 |
| net_profit_factor | 0.5670 |
| net_win_rate | 0.4579 |
| gross_profit_factor | 0.9274 |
| gross_win_rate | 0.4813 |
| sharpe_ratio | -3.2638 |
| sortino_ratio | -0.9116 |
| max_drawdown | 0.4503 |
| cagr | -0.3495 |
| net_avg_win | 59.4851 |
| net_avg_loss | -88.6288 |
| avg_hold_time_bars | 16.7477 |
| exposure | 0.2987 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

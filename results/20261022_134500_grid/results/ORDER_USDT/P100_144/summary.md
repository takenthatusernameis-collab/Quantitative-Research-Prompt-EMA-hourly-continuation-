# EMA Hourly Continuation — ORDER/USDT P100_144

**Symbol:** ORDER/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 242 |
| net_profit_factor | 0.6279 |
| net_win_rate | 0.5248 |
| gross_profit_factor | 1.1511 |
| gross_win_rate | 0.5331 |
| sharpe_ratio | -2.9473 |
| sortino_ratio | -0.8797 |
| max_drawdown | 0.5037 |
| cagr | -0.3441 |
| net_avg_win | 58.3185 |
| net_avg_loss | -102.5624 |
| avg_hold_time_bars | 5.3182 |
| exposure | 0.1072 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

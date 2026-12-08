# EMA Hourly Continuation — GHX/USDT P8_144

**Symbol:** GHX/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.3202 |
| net_win_rate | 0.3564 |
| gross_profit_factor | 0.5106 |
| gross_win_rate | 0.3646 |
| sharpe_ratio | -7.8268 |
| sortino_ratio | -2.8294 |
| max_drawdown | 0.8566 |
| cagr | -0.7562 |
| net_avg_win | 31.2286 |
| net_avg_loss | -53.9997 |
| avg_hold_time_bars | 21.6409 |
| exposure | 0.6528 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

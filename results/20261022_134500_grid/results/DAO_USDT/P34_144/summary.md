# EMA Hourly Continuation — DAO/USDT P34_144

**Symbol:** DAO/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.2280 |
| net_win_rate | 0.3236 |
| gross_profit_factor | 0.4096 |
| gross_win_rate | 0.3285 |
| sharpe_ratio | -9.9040 |
| sortino_ratio | -3.8632 |
| max_drawdown | 0.9281 |
| cagr | -0.8498 |
| net_avg_win | 20.5481 |
| net_avg_loss | -43.1204 |
| avg_hold_time_bars | 11.3844 |
| exposure | 0.3899 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

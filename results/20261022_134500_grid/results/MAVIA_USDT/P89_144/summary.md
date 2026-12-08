# EMA Hourly Continuation — MAVIA/USDT P89_144

**Symbol:** MAVIA/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.4275 |
| net_win_rate | 0.4228 |
| gross_profit_factor | 0.7465 |
| gross_win_rate | 0.4329 |
| sharpe_ratio | -5.8292 |
| sortino_ratio | -1.9230 |
| max_drawdown | 0.7219 |
| cagr | -0.6072 |
| net_avg_win | 42.7795 |
| net_avg_loss | -73.3122 |
| avg_hold_time_bars | 5.0000 |
| exposure | 0.1242 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

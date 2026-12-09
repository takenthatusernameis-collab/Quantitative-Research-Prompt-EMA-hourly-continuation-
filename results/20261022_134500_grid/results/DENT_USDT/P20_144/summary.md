# EMA Hourly Continuation — DENT/USDT P20_144

**Symbol:** DENT/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.5830 |
| net_win_rate | 0.4226 |
| gross_profit_factor | 0.7595 |
| gross_win_rate | 0.4268 |
| sharpe_ratio | -3.6196 |
| sortino_ratio | -1.0662 |
| max_drawdown | 0.5010 |
| cagr | -0.3938 |
| net_avg_win | 68.6958 |
| net_avg_loss | -86.2355 |
| avg_hold_time_bars | 34.1213 |
| exposure | 0.6796 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

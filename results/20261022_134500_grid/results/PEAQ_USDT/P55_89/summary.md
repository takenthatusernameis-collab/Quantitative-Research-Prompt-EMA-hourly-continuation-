# EMA Hourly Continuation — PEAQ/USDT P55_89

**Symbol:** PEAQ/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.4944 |
| net_win_rate | 0.4631 |
| gross_profit_factor | 0.8568 |
| gross_win_rate | 0.4866 |
| sharpe_ratio | -4.6765 |
| sortino_ratio | -1.5298 |
| max_drawdown | 0.6864 |
| cagr | -0.5297 |
| net_avg_win | 45.6409 |
| net_avg_loss | -79.6285 |
| avg_hold_time_bars | 6.5570 |
| exposure | 0.1628 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

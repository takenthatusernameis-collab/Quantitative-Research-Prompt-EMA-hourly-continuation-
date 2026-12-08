# EMA Hourly Continuation — LRC/USDT P26_144

**Symbol:** LRC/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 412 |
| net_profit_factor | 0.5307 |
| net_win_rate | 0.4393 |
| gross_profit_factor | 0.8100 |
| gross_win_rate | 0.4466 |
| sharpe_ratio | -5.3762 |
| sortino_ratio | -2.0817 |
| max_drawdown | 0.7455 |
| cagr | -0.6292 |
| net_avg_win | 46.4349 |
| net_avg_loss | -68.5530 |
| avg_hold_time_bars | 13.0680 |
| exposure | 0.4487 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

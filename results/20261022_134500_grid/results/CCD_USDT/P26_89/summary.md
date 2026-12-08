# EMA Hourly Continuation — CCD/USDT P26_89

**Symbol:** CCD/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 597 |
| net_profit_factor | 0.4348 |
| net_win_rate | 0.4389 |
| gross_profit_factor | 0.8474 |
| gross_win_rate | 0.4523 |
| sharpe_ratio | -5.3911 |
| sortino_ratio | -1.8283 |
| max_drawdown | 0.9038 |
| cagr | -0.6002 |
| net_avg_win | 26.4579 |
| net_avg_loss | -47.5879 |
| avg_hold_time_bars | 11.0653 |
| exposure | 0.2989 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

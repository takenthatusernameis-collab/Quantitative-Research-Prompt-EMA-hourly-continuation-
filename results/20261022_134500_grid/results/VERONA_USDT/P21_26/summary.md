# EMA Hourly Continuation — VERONA/USDT P21_26

**Symbol:** VERONA/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 467 |
| net_profit_factor | 0.2766 |
| net_win_rate | 0.3340 |
| gross_profit_factor | 0.7221 |
| gross_win_rate | 0.3983 |
| sharpe_ratio | -12.2257 |
| sortino_ratio | -5.2257 |
| max_drawdown | 0.9790 |
| cagr | -0.9382 |
| net_avg_win | 23.9741 |
| net_avg_loss | -43.4701 |
| avg_hold_time_bars | 3.1413 |
| exposure | 0.1222 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

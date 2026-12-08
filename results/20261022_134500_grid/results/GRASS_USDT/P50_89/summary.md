# EMA Hourly Continuation — GRASS/USDT P50_89

**Symbol:** GRASS/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.6010 |
| net_win_rate | 0.4749 |
| gross_profit_factor | 0.9569 |
| gross_win_rate | 0.4821 |
| sharpe_ratio | -4.4788 |
| sortino_ratio | -1.7577 |
| max_drawdown | 0.6806 |
| cagr | -0.5624 |
| net_avg_win | 51.2839 |
| net_avg_loss | -77.1910 |
| avg_hold_time_bars | 4.9379 |
| exposure | 0.1724 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

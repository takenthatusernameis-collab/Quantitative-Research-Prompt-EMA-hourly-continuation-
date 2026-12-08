# EMA Hourly Continuation — NAKA/USDT P20_89

**Symbol:** NAKA/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.5319 |
| net_win_rate | 0.4332 |
| gross_profit_factor | 0.8678 |
| gross_win_rate | 0.4451 |
| sharpe_ratio | -5.7285 |
| sortino_ratio | -1.9589 |
| max_drawdown | 0.7686 |
| cagr | -0.6407 |
| net_avg_win | 58.6737 |
| net_avg_loss | -84.3210 |
| avg_hold_time_bars | 15.6409 |
| exposure | 0.4392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

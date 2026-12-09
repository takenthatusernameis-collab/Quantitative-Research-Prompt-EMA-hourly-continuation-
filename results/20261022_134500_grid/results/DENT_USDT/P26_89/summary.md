# EMA Hourly Continuation — DENT/USDT P26_89

**Symbol:** DENT/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 589 |
| net_profit_factor | 0.4013 |
| net_win_rate | 0.3582 |
| gross_profit_factor | 0.6087 |
| gross_win_rate | 0.3633 |
| sharpe_ratio | -9.5658 |
| sortino_ratio | -4.4210 |
| max_drawdown | 0.9467 |
| cagr | -0.8808 |
| net_avg_win | 30.0431 |
| net_avg_loss | -41.7883 |
| avg_hold_time_bars | 6.7980 |
| exposure | 0.3337 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GHX/USDT P50_89

**Symbol:** GHX/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 391 |
| net_profit_factor | 0.2217 |
| net_win_rate | 0.3350 |
| gross_profit_factor | 0.4437 |
| gross_win_rate | 0.3529 |
| sharpe_ratio | -10.0628 |
| sortino_ratio | -3.8508 |
| max_drawdown | 0.9305 |
| cagr | -0.8558 |
| net_avg_win | 20.2171 |
| net_avg_loss | -45.9375 |
| avg_hold_time_bars | 5.1407 |
| exposure | 0.1675 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

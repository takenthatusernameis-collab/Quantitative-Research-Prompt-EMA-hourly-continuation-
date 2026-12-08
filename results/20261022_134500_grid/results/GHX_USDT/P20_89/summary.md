# EMA Hourly Continuation — GHX/USDT P20_89

**Symbol:** GHX/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 451 |
| net_profit_factor | 0.2957 |
| net_win_rate | 0.3747 |
| gross_profit_factor | 0.5606 |
| gross_win_rate | 0.3858 |
| sharpe_ratio | -9.0241 |
| sortino_ratio | -3.6468 |
| max_drawdown | 0.9209 |
| cagr | -0.8407 |
| net_avg_win | 22.8347 |
| net_avg_loss | -46.2813 |
| avg_hold_time_bars | 8.9490 |
| exposure | 0.3363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

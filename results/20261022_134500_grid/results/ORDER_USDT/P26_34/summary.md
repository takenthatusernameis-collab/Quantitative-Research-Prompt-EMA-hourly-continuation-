# EMA Hourly Continuation — ORDER/USDT P26_34

**Symbol:** ORDER/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 561 |
| net_profit_factor | 0.2893 |
| net_win_rate | 0.3868 |
| gross_profit_factor | 0.6861 |
| gross_win_rate | 0.4439 |
| sharpe_ratio | -11.3853 |
| sortino_ratio | -5.2168 |
| max_drawdown | 0.9743 |
| cagr | -0.9301 |
| net_avg_win | 18.2649 |
| net_avg_loss | -39.8317 |
| avg_hold_time_bars | 2.5936 |
| exposure | 0.1212 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

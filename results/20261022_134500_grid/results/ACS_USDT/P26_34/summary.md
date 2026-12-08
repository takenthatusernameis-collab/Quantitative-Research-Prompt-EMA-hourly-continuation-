# EMA Hourly Continuation — ACS/USDT P26_34

**Symbol:** ACS/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 728 |
| net_profit_factor | 0.1540 |
| net_win_rate | 0.2624 |
| gross_profit_factor | 0.5228 |
| gross_win_rate | 0.3159 |
| sharpe_ratio | -18.2641 |
| sortino_ratio | -9.7466 |
| max_drawdown | 0.9993 |
| cagr | -0.9946 |
| net_avg_win | 9.5230 |
| net_avg_loss | -21.9952 |
| avg_hold_time_bars | 3.3462 |
| exposure | 0.2013 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

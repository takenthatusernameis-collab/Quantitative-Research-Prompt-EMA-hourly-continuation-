# EMA Hourly Continuation — NATIX/USDT P12_34

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 654 |
| net_profit_factor | 0.2796 |
| net_win_rate | 0.3471 |
| gross_profit_factor | 0.6842 |
| gross_win_rate | 0.3609 |
| sharpe_ratio | -12.4042 |
| sortino_ratio | -6.0769 |
| max_drawdown | 0.9850 |
| cagr | -0.9533 |
| net_avg_win | 16.8427 |
| net_avg_loss | -32.0206 |
| avg_hold_time_bars | 4.8043 |
| exposure | 0.2618 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

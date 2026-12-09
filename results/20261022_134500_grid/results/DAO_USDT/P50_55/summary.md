# EMA Hourly Continuation — DAO/USDT P50_55

**Symbol:** DAO/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 618 |
| net_profit_factor | 0.0907 |
| net_win_rate | 0.1909 |
| gross_profit_factor | 0.2594 |
| gross_win_rate | 0.2443 |
| sharpe_ratio | -19.8863 |
| sortino_ratio | -10.3456 |
| max_drawdown | 0.9996 |
| cagr | -0.9965 |
| net_avg_win | 8.4468 |
| net_avg_loss | -21.9849 |
| avg_hold_time_bars | 2.5194 |
| exposure | 0.1298 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

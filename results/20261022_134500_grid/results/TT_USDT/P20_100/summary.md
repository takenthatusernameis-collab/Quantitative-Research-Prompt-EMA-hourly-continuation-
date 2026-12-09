# EMA Hourly Continuation — TT/USDT P20_100

**Symbol:** TT/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 868 |
| net_profit_factor | 0.4236 |
| net_win_rate | 0.3387 |
| gross_profit_factor | 0.7103 |
| gross_win_rate | 0.3491 |
| sharpe_ratio | -9.5521 |
| sortino_ratio | -3.9556 |
| max_drawdown | 0.9924 |
| cagr | -0.8522 |
| net_avg_win | 24.7932 |
| net_avg_loss | -29.9804 |
| avg_hold_time_bars | 12.0979 |
| exposure | 0.4752 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

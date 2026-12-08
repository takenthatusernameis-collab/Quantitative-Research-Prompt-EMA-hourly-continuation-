# EMA Hourly Continuation — ACT/USDT P21_200

**Symbol:** ACT/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 161 |
| net_profit_factor | 0.7230 |
| net_win_rate | 0.4720 |
| gross_profit_factor | 0.9145 |
| gross_win_rate | 0.4783 |
| sharpe_ratio | -1.6988 |
| sortino_ratio | -0.4152 |
| max_drawdown | 0.2426 |
| cagr | -0.1728 |
| net_avg_win | 78.5956 |
| net_avg_loss | -97.1932 |
| avg_hold_time_bars | 51.3913 |
| exposure | 0.6895 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

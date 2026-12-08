# EMA Hourly Continuation — NAKA/USDT P20_144

**Symbol:** NAKA/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 251 |
| net_profit_factor | 0.6895 |
| net_win_rate | 0.4861 |
| gross_profit_factor | 0.9851 |
| gross_win_rate | 0.4940 |
| sharpe_ratio | -2.5769 |
| sortino_ratio | -0.7757 |
| max_drawdown | 0.4223 |
| cagr | -0.3093 |
| net_avg_win | 72.3704 |
| net_avg_loss | -99.2659 |
| avg_hold_time_bars | 28.5538 |
| exposure | 0.5972 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

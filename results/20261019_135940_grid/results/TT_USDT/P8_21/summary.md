# EMA Hourly Continuation — TT/USDT P8_21

**Symbol:** TT/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1647 |
| net_profit_factor | 0.1934 |
| net_win_rate | 0.2890 |
| gross_profit_factor | 0.5320 |
| gross_win_rate | 0.3115 |
| sharpe_ratio | -17.9541 |
| sortino_ratio | -10.3992 |
| max_drawdown | 1.0000 |
| cagr | -0.9952 |
| net_avg_win | 5.0359 |
| net_avg_loss | -10.5867 |
| avg_hold_time_bars | 4.1451 |
| exposure | 0.3089 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

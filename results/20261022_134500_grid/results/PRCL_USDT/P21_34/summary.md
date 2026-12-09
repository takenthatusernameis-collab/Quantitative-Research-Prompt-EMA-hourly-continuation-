# EMA Hourly Continuation — PRCL/USDT P21_34

**Symbol:** PRCL/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 659 |
| net_profit_factor | 0.4164 |
| net_win_rate | 0.3945 |
| gross_profit_factor | 0.7882 |
| gross_win_rate | 0.4294 |
| sharpe_ratio | -10.5829 |
| sortino_ratio | -5.2167 |
| max_drawdown | 0.9707 |
| cagr | -0.9224 |
| net_avg_win | 26.6439 |
| net_avg_loss | -41.6908 |
| avg_hold_time_bars | 2.6206 |
| exposure | 0.1427 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

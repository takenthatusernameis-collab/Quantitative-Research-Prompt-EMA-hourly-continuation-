# EMA Hourly Continuation — F/USDT P89_200

**Symbol:** F/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.6692 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0198 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -2.6056 |
| sortino_ratio | -0.7610 |
| max_drawdown | 0.3929 |
| cagr | -0.3004 |
| net_avg_win | 67.4828 |
| net_avg_loss | -100.8472 |
| avg_hold_time_bars | 9.4009 |
| exposure | 0.1817 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

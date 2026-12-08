# EMA Hourly Continuation — ADX/USDT P21_89

**Symbol:** ADX/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.6296 |
| net_win_rate | 0.5177 |
| gross_profit_factor | 1.1515 |
| gross_win_rate | 0.5434 |
| sharpe_ratio | -3.2101 |
| sortino_ratio | -1.0837 |
| max_drawdown | 0.5230 |
| cagr | -0.4045 |
| net_avg_win | 53.6636 |
| net_avg_loss | -91.4882 |
| avg_hold_time_bars | 13.8682 |
| exposure | 0.3594 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

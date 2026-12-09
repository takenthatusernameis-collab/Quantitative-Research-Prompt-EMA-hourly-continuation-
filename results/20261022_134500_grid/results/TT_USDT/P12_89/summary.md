# EMA Hourly Continuation — TT/USDT P12_89

**Symbol:** TT/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1009 |
| net_profit_factor | 0.4248 |
| net_win_rate | 0.3122 |
| gross_profit_factor | 0.6999 |
| gross_win_rate | 0.3261 |
| sharpe_ratio | -11.3761 |
| sortino_ratio | -5.0829 |
| max_drawdown | 0.9982 |
| cagr | -0.9162 |
| net_avg_win | 23.4029 |
| net_avg_loss | -25.0039 |
| avg_hold_time_bars | 11.3409 |
| exposure | 0.5178 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

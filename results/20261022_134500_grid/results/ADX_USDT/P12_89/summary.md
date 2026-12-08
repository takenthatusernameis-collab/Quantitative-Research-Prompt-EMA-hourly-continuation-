# EMA Hourly Continuation — ADX/USDT P12_89

**Symbol:** ADX/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 328 |
| net_profit_factor | 0.5917 |
| net_win_rate | 0.4939 |
| gross_profit_factor | 1.0293 |
| gross_win_rate | 0.5061 |
| sharpe_ratio | -3.8809 |
| sortino_ratio | -1.3457 |
| max_drawdown | 0.5969 |
| cagr | -0.4732 |
| net_avg_win | 52.2782 |
| net_avg_loss | -86.2218 |
| avg_hold_time_bars | 18.7043 |
| exposure | 0.5112 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

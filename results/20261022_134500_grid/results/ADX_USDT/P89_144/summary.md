# EMA Hourly Continuation — ADX/USDT P89_144

**Symbol:** ADX/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 258 |
| net_profit_factor | 0.5221 |
| net_win_rate | 0.5116 |
| gross_profit_factor | 1.2085 |
| gross_win_rate | 0.5388 |
| sharpe_ratio | -4.3231 |
| sortino_ratio | -1.3086 |
| max_drawdown | 0.6083 |
| cagr | -0.4889 |
| net_avg_win | 49.7632 |
| net_avg_loss | -99.8520 |
| avg_hold_time_bars | 5.0116 |
| exposure | 0.1077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PNUT/USDT P50_89

**Symbol:** PNUT/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.4606 |
| net_win_rate | 0.4080 |
| gross_profit_factor | 0.8220 |
| gross_win_rate | 0.4245 |
| sharpe_ratio | -7.6158 |
| sortino_ratio | -2.9941 |
| max_drawdown | 0.8670 |
| cagr | -0.7679 |
| net_avg_win | 42.7921 |
| net_avg_loss | -64.0350 |
| avg_hold_time_bars | 5.2288 |
| exposure | 0.1832 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

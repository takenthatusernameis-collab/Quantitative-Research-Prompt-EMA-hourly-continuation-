# EMA Hourly Continuation — MBL/USDT P50_89

**Symbol:** MBL/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 418 |
| net_profit_factor | 0.2166 |
| net_win_rate | 0.3206 |
| gross_profit_factor | 0.5685 |
| gross_win_rate | 0.3421 |
| sharpe_ratio | -11.5267 |
| sortino_ratio | -4.5629 |
| max_drawdown | 0.9613 |
| cagr | -0.9040 |
| net_avg_win | 19.8255 |
| net_avg_loss | -43.1807 |
| avg_hold_time_bars | 8.0144 |
| exposure | 0.2769 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

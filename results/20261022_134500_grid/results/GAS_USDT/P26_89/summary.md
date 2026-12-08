# EMA Hourly Continuation — GAS/USDT P26_89

**Symbol:** GAS/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 371 |
| net_profit_factor | 0.4388 |
| net_win_rate | 0.4259 |
| gross_profit_factor | 0.8113 |
| gross_win_rate | 0.4474 |
| sharpe_ratio | -6.6663 |
| sortino_ratio | -2.4562 |
| max_drawdown | 0.8191 |
| cagr | -0.6967 |
| net_avg_win | 39.8235 |
| net_avg_loss | -67.3285 |
| avg_hold_time_bars | 11.0863 |
| exposure | 0.3427 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

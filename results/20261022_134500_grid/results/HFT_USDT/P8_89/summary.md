# EMA Hourly Continuation — HFT/USDT P8_89

**Symbol:** HFT/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 519 |
| net_profit_factor | 0.5616 |
| net_win_rate | 0.4355 |
| gross_profit_factor | 0.8018 |
| gross_win_rate | 0.4374 |
| sharpe_ratio | -5.6206 |
| sortino_ratio | -2.4143 |
| max_drawdown | 0.8104 |
| cagr | -0.6862 |
| net_avg_win | 45.2402 |
| net_avg_loss | -62.1399 |
| avg_hold_time_bars | 13.3911 |
| exposure | 0.5744 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

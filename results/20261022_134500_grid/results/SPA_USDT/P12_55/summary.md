# EMA Hourly Continuation — SPA/USDT P12_55

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 485 |
| net_profit_factor | 0.3675 |
| net_win_rate | 0.3753 |
| gross_profit_factor | 0.6950 |
| gross_win_rate | 0.3938 |
| sharpe_ratio | -9.0025 |
| sortino_ratio | -3.7939 |
| max_drawdown | 0.9228 |
| cagr | -0.8435 |
| net_avg_win | 29.4106 |
| net_avg_loss | -48.0666 |
| avg_hold_time_bars | 9.5691 |
| exposure | 0.3867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

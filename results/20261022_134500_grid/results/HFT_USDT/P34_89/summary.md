# EMA Hourly Continuation — HFT/USDT P34_89

**Symbol:** HFT/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 445 |
| net_profit_factor | 0.5328 |
| net_win_rate | 0.4449 |
| gross_profit_factor | 0.8696 |
| gross_win_rate | 0.4472 |
| sharpe_ratio | -5.7092 |
| sortino_ratio | -2.2534 |
| max_drawdown | 0.7903 |
| cagr | -0.6717 |
| net_avg_win | 45.2273 |
| net_avg_loss | -68.0453 |
| avg_hold_time_bars | 6.7933 |
| exposure | 0.2499 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SD/USDT P26_55

**Symbol:** SD/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 484 |
| net_profit_factor | 0.3471 |
| net_win_rate | 0.3698 |
| gross_profit_factor | 0.6443 |
| gross_win_rate | 0.3864 |
| sharpe_ratio | -9.3673 |
| sortino_ratio | -3.9560 |
| max_drawdown | 0.9324 |
| cagr | -0.8541 |
| net_avg_win | 27.6211 |
| net_avg_loss | -46.6998 |
| avg_hold_time_bars | 5.5393 |
| exposure | 0.2216 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — XAVA/USDT P50_55

**Symbol:** XAVA/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 320 |
| net_profit_factor | 0.0642 |
| net_win_rate | 0.2344 |
| gross_profit_factor | 0.5073 |
| gross_win_rate | 0.3438 |
| sharpe_ratio | -14.3566 |
| sortino_ratio | -5.7203 |
| max_drawdown | 0.9887 |
| cagr | -0.9622 |
| net_avg_win | 9.0489 |
| net_avg_loss | -43.1269 |
| avg_hold_time_bars | 4.0000 |
| exposure | 0.1067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — HFT/USDT P50_200

**Symbol:** HFT/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 255 |
| net_profit_factor | 0.6935 |
| net_win_rate | 0.4902 |
| gross_profit_factor | 0.9739 |
| gross_win_rate | 0.4941 |
| sharpe_ratio | -2.4492 |
| sortino_ratio | -0.7423 |
| max_drawdown | 0.4007 |
| cagr | -0.2984 |
| net_avg_win | 70.0463 |
| net_avg_loss | -97.1255 |
| avg_hold_time_bars | 17.8941 |
| exposure | 0.3771 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

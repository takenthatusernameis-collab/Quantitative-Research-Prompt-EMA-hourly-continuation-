# EMA Hourly Continuation — WOD/USDT P34_200

**Symbol:** WOD/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 226 |
| net_profit_factor | 0.6764 |
| net_win_rate | 0.4779 |
| gross_profit_factor | 0.9022 |
| gross_win_rate | 0.4779 |
| sharpe_ratio | -2.3282 |
| sortino_ratio | -0.6721 |
| max_drawdown | 0.3782 |
| cagr | -0.2682 |
| net_avg_win | 67.3677 |
| net_avg_loss | -91.1506 |
| avg_hold_time_bars | 26.1416 |
| exposure | 0.4923 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — LMWR/USDT P12_20

**Symbol:** LMWR/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 865 |
| net_profit_factor | 0.2562 |
| net_win_rate | 0.3422 |
| gross_profit_factor | 0.7055 |
| gross_win_rate | 0.3850 |
| sharpe_ratio | -16.8028 |
| sortino_ratio | -9.6115 |
| max_drawdown | 0.9991 |
| cagr | -0.9942 |
| net_avg_win | 11.6268 |
| net_avg_loss | -23.6078 |
| avg_hold_time_bars | 2.8046 |
| exposure | 0.2022 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

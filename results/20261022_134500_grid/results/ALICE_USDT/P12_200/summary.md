# EMA Hourly Continuation — ALICE/USDT P12_200

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 321 |
| net_profit_factor | 0.6537 |
| net_win_rate | 0.4766 |
| gross_profit_factor | 0.9318 |
| gross_win_rate | 0.4860 |
| sharpe_ratio | -3.1209 |
| sortino_ratio | -1.0617 |
| max_drawdown | 0.5317 |
| cagr | -0.3971 |
| net_avg_win | 61.6939 |
| net_avg_loss | -85.9458 |
| avg_hold_time_bars | 23.2430 |
| exposure | 0.6218 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

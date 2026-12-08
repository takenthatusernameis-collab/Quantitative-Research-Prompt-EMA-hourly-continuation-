# EMA Hourly Continuation — SUPRA/USDT P26_34

**Symbol:** SUPRA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 661 |
| net_profit_factor | 0.3587 |
| net_win_rate | 0.3555 |
| gross_profit_factor | 0.7284 |
| gross_win_rate | 0.3646 |
| sharpe_ratio | -13.2354 |
| sortino_ratio | -6.5642 |
| max_drawdown | 0.9913 |
| cagr | -0.9682 |
| net_avg_win | 23.5892 |
| net_avg_loss | -36.2787 |
| avg_hold_time_bars | 1.8971 |
| exposure | 0.1045 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

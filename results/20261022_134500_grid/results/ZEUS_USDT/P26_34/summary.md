# EMA Hourly Continuation — ZEUS/USDT P26_34

**Symbol:** ZEUS/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 766 |
| net_profit_factor | 0.3359 |
| net_win_rate | 0.3107 |
| gross_profit_factor | 0.7132 |
| gross_win_rate | 0.3329 |
| sharpe_ratio | -15.7668 |
| sortino_ratio | -8.5170 |
| max_drawdown | 0.9974 |
| cagr | -0.9866 |
| net_avg_win | 21.1972 |
| net_avg_loss | -28.4428 |
| avg_hold_time_bars | 1.9295 |
| exposure | 0.1232 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

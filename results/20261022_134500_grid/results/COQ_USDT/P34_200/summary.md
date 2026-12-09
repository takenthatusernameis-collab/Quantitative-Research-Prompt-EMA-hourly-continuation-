# EMA Hourly Continuation — COQ/USDT P34_200

**Symbol:** COQ/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 228 |
| net_profit_factor | 0.5279 |
| net_win_rate | 0.3991 |
| gross_profit_factor | 0.6843 |
| gross_win_rate | 0.4035 |
| sharpe_ratio | -4.1507 |
| sortino_ratio | -1.1938 |
| max_drawdown | 0.5660 |
| cagr | -0.4310 |
| net_avg_win | 66.1062 |
| net_avg_loss | -83.1834 |
| avg_hold_time_bars | 24.2281 |
| exposure | 0.4603 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DAO/USDT P12_100

**Symbol:** DAO/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 575 |
| net_profit_factor | 0.2410 |
| net_win_rate | 0.3165 |
| gross_profit_factor | 0.4290 |
| gross_win_rate | 0.3252 |
| sharpe_ratio | -11.8715 |
| sortino_ratio | -5.4459 |
| max_drawdown | 0.9768 |
| cagr | -0.9341 |
| net_avg_win | 17.0243 |
| net_avg_loss | -32.7163 |
| avg_hold_time_bars | 11.5965 |
| exposure | 0.5557 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

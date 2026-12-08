# EMA Hourly Continuation — GIGA/USDT P26_200

**Symbol:** GIGA/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.6719 |
| net_win_rate | 0.4609 |
| gross_profit_factor | 0.8841 |
| gross_win_rate | 0.4650 |
| sharpe_ratio | -2.6768 |
| sortino_ratio | -0.7951 |
| max_drawdown | 0.4431 |
| cagr | -0.3112 |
| net_avg_win | 73.5727 |
| net_avg_loss | -93.6234 |
| avg_hold_time_bars | 28.0165 |
| exposure | 0.5627 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

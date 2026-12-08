# EMA Hourly Continuation — QTUM/USDT P34_200

**Symbol:** QTUM/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 137 |
| net_profit_factor | 0.6820 |
| net_win_rate | 0.4964 |
| gross_profit_factor | 0.9975 |
| gross_win_rate | 0.5036 |
| sharpe_ratio | -1.8439 |
| sortino_ratio | -0.4121 |
| max_drawdown | 0.2620 |
| cagr | -0.1800 |
| net_avg_win | 75.0674 |
| net_avg_loss | -108.4792 |
| avg_hold_time_bars | 59.3431 |
| exposure | 0.6775 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

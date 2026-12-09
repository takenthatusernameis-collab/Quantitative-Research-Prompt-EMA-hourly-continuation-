# EMA Hourly Continuation — WILD/USDT P26_89

**Symbol:** WILD/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 394 |
| net_profit_factor | 0.6837 |
| net_win_rate | 0.4594 |
| gross_profit_factor | 0.9358 |
| gross_win_rate | 0.4645 |
| sharpe_ratio | -3.7557 |
| sortino_ratio | -1.4295 |
| max_drawdown | 0.6358 |
| cagr | -0.4838 |
| net_avg_win | 71.1458 |
| net_avg_loss | -88.4268 |
| avg_hold_time_bars | 10.0533 |
| exposure | 0.3301 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

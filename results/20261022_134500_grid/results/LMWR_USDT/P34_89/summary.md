# EMA Hourly Continuation — LMWR/USDT P34_89

**Symbol:** LMWR/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 466 |
| net_profit_factor | 0.3754 |
| net_win_rate | 0.4227 |
| gross_profit_factor | 0.7076 |
| gross_win_rate | 0.4399 |
| sharpe_ratio | -7.4102 |
| sortino_ratio | -3.0543 |
| max_drawdown | 0.8744 |
| cagr | -0.7710 |
| net_avg_win | 26.4543 |
| net_avg_loss | -51.6113 |
| avg_hold_time_bars | 7.3197 |
| exposure | 0.2843 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

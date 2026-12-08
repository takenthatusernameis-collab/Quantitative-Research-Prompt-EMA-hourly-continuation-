# EMA Hourly Continuation — SUKU/USDT P8_89

**Symbol:** SUKU/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 769 |
| net_profit_factor | 0.6324 |
| net_win_rate | 0.4460 |
| gross_profit_factor | 0.9647 |
| gross_win_rate | 0.4590 |
| sharpe_ratio | -5.0169 |
| sortino_ratio | -1.9562 |
| max_drawdown | 0.9052 |
| cagr | -0.6059 |
| net_avg_win | 45.3218 |
| net_avg_loss | -57.7011 |
| avg_hold_time_bars | 15.4434 |
| exposure | 0.5398 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

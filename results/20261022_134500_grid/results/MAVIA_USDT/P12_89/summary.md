# EMA Hourly Continuation — MAVIA/USDT P12_89

**Symbol:** MAVIA/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 453 |
| net_profit_factor | 0.5058 |
| net_win_rate | 0.4349 |
| gross_profit_factor | 0.8064 |
| gross_win_rate | 0.4481 |
| sharpe_ratio | -6.1042 |
| sortino_ratio | -2.4513 |
| max_drawdown | 0.8262 |
| cagr | -0.7029 |
| net_avg_win | 42.1051 |
| net_avg_loss | -64.0556 |
| avg_hold_time_bars | 14.7020 |
| exposure | 0.5550 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

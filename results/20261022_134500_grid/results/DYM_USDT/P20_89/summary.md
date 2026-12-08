# EMA Hourly Continuation — DYM/USDT P20_89

**Symbol:** DYM/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 354 |
| net_profit_factor | 0.6928 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0646 |
| gross_win_rate | 0.5169 |
| sharpe_ratio | -2.8478 |
| sortino_ratio | -1.0245 |
| max_drawdown | 0.4896 |
| cagr | -0.3840 |
| net_avg_win | 61.7834 |
| net_avg_loss | -89.1856 |
| avg_hold_time_bars | 14.3588 |
| exposure | 0.4236 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

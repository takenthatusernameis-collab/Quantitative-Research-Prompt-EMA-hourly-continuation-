# EMA Hourly Continuation — MAVIA/USDT P8_34

**Symbol:** MAVIA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 816 |
| net_profit_factor | 0.4354 |
| net_win_rate | 0.4338 |
| gross_profit_factor | 0.7835 |
| gross_win_rate | 0.4473 |
| sharpe_ratio | -9.6821 |
| sortino_ratio | -5.2584 |
| max_drawdown | 0.9729 |
| cagr | -0.9256 |
| net_avg_win | 21.1676 |
| net_avg_loss | -37.2487 |
| avg_hold_time_bars | 5.5674 |
| exposure | 0.3786 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

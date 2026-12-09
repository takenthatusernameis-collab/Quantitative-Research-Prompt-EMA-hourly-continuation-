# EMA Hourly Continuation — COQ/USDT P50_144

**Symbol:** COQ/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.4186 |
| net_win_rate | 0.3655 |
| gross_profit_factor | 0.5983 |
| gross_win_rate | 0.3655 |
| sharpe_ratio | -6.8931 |
| sortino_ratio | -2.4254 |
| max_drawdown | 0.8085 |
| cagr | -0.6906 |
| net_avg_win | 46.0461 |
| net_avg_loss | -63.3665 |
| avg_hold_time_bars | 7.9240 |
| exposure | 0.2258 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

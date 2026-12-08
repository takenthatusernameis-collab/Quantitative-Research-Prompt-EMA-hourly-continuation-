# EMA Hourly Continuation — C98/USDT P20_55

**Symbol:** C98/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.4827 |
| net_win_rate | 0.4449 |
| gross_profit_factor | 0.8445 |
| gross_win_rate | 0.4669 |
| sharpe_ratio | -6.5497 |
| sortino_ratio | -2.8070 |
| max_drawdown | 0.8448 |
| cagr | -0.7376 |
| net_avg_win | 35.3044 |
| net_avg_loss | -58.6194 |
| avg_hold_time_bars | 6.7976 |
| exposure | 0.2827 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

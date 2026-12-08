# EMA Hourly Continuation — XAVA/USDT P20_89

**Symbol:** XAVA/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.2988 |
| net_win_rate | 0.3910 |
| gross_profit_factor | 0.6866 |
| gross_win_rate | 0.4135 |
| sharpe_ratio | -7.7808 |
| sortino_ratio | -2.6258 |
| max_drawdown | 0.8622 |
| cagr | -0.7504 |
| net_avg_win | 29.7107 |
| net_avg_loss | -63.8464 |
| avg_hold_time_bars | 17.0545 |
| exposure | 0.4434 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DYM/USDT P21_26

**Symbol:** DYM/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 576 |
| net_profit_factor | 0.2423 |
| net_win_rate | 0.4010 |
| gross_profit_factor | 0.7743 |
| gross_win_rate | 0.4635 |
| sharpe_ratio | -11.4275 |
| sortino_ratio | -5.2757 |
| max_drawdown | 0.9780 |
| cagr | -0.9371 |
| net_avg_win | 13.5335 |
| net_avg_loss | -37.3914 |
| avg_hold_time_bars | 2.7361 |
| exposure | 0.1313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

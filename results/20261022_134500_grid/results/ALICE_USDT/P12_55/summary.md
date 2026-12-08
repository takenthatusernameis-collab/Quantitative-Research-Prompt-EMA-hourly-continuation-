# EMA Hourly Continuation — ALICE/USDT P12_55

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 577 |
| net_profit_factor | 0.5330 |
| net_win_rate | 0.4419 |
| gross_profit_factor | 0.8524 |
| gross_win_rate | 0.4523 |
| sharpe_ratio | -6.9696 |
| sortino_ratio | -3.1979 |
| max_drawdown | 0.8796 |
| cagr | -0.7843 |
| net_avg_win | 39.2770 |
| net_avg_loss | -58.3611 |
| avg_hold_time_bars | 7.5581 |
| exposure | 0.3634 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

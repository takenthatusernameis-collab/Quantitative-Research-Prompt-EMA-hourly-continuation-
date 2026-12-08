# EMA Hourly Continuation — VIRTUAL/USDT P12_55

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 550 |
| net_profit_factor | 0.5609 |
| net_win_rate | 0.4709 |
| gross_profit_factor | 0.8797 |
| gross_win_rate | 0.4745 |
| sharpe_ratio | -5.5606 |
| sortino_ratio | -2.4588 |
| max_drawdown | 0.8223 |
| cagr | -0.7009 |
| net_avg_win | 40.0131 |
| net_avg_loss | -63.4890 |
| avg_hold_time_bars | 8.2964 |
| exposure | 0.3771 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

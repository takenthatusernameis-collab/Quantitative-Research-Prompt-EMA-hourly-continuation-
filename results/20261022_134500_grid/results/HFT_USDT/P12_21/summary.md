# EMA Hourly Continuation — HFT/USDT P12_21

**Symbol:** HFT/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 885 |
| net_profit_factor | 0.2732 |
| net_win_rate | 0.3616 |
| gross_profit_factor | 0.5905 |
| gross_win_rate | 0.3763 |
| sharpe_ratio | -14.6013 |
| sortino_ratio | -8.3329 |
| max_drawdown | 0.9970 |
| cagr | -0.9851 |
| net_avg_win | 11.7110 |
| net_avg_loss | -24.2791 |
| avg_hold_time_bars | 2.2712 |
| exposure | 0.1661 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

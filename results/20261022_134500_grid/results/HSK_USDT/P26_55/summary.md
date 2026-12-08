# EMA Hourly Continuation — HSK/USDT P26_55

**Symbol:** HSK/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 426 |
| net_profit_factor | 0.3412 |
| net_win_rate | 0.3732 |
| gross_profit_factor | 0.7642 |
| gross_win_rate | 0.4296 |
| sharpe_ratio | -10.2864 |
| sortino_ratio | -4.0689 |
| max_drawdown | 0.9531 |
| cagr | -0.8850 |
| net_avg_win | 30.9330 |
| net_avg_loss | -53.9849 |
| avg_hold_time_bars | 6.6479 |
| exposure | 0.2341 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SPX/USDT P20_55

**Symbol:** SPX/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 565 |
| net_profit_factor | 0.5766 |
| net_win_rate | 0.4584 |
| gross_profit_factor | 0.8861 |
| gross_win_rate | 0.4655 |
| sharpe_ratio | -5.9994 |
| sortino_ratio | -2.6809 |
| max_drawdown | 0.8433 |
| cagr | -0.7322 |
| net_avg_win | 44.0623 |
| net_avg_loss | -64.6782 |
| avg_hold_time_bars | 4.8584 |
| exposure | 0.2269 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

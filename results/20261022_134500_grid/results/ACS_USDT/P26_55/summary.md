# EMA Hourly Continuation — ACS/USDT P26_55

**Symbol:** ACS/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 617 |
| net_profit_factor | 0.2603 |
| net_win_rate | 0.3193 |
| gross_profit_factor | 0.5380 |
| gross_win_rate | 0.3404 |
| sharpe_ratio | -13.5441 |
| sortino_ratio | -6.4635 |
| max_drawdown | 0.9899 |
| cagr | -0.9634 |
| net_avg_win | 17.6764 |
| net_avg_loss | -31.8532 |
| avg_hold_time_bars | 5.7439 |
| exposure | 0.2929 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

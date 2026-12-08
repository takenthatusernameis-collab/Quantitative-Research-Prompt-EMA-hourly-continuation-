# EMA Hourly Continuation — ELA/USDT P34_89

**Symbol:** ELA/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.3795 |
| net_win_rate | 0.3987 |
| gross_profit_factor | 0.6914 |
| gross_win_rate | 0.4053 |
| sharpe_ratio | -7.8428 |
| sortino_ratio | -3.1650 |
| max_drawdown | 0.8843 |
| cagr | -0.7902 |
| net_avg_win | 30.1452 |
| net_avg_loss | -52.6589 |
| avg_hold_time_bars | 6.9866 |
| exposure | 0.2614 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

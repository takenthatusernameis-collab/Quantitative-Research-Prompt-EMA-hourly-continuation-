# EMA Hourly Continuation — ELA/USDT P12_34

**Symbol:** ELA/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 769 |
| net_profit_factor | 0.3552 |
| net_win_rate | 0.3732 |
| gross_profit_factor | 0.6831 |
| gross_win_rate | 0.3901 |
| sharpe_ratio | -12.4312 |
| sortino_ratio | -6.5891 |
| max_drawdown | 0.9900 |
| cagr | -0.9636 |
| net_avg_win | 18.9916 |
| net_avg_loss | -31.8335 |
| avg_hold_time_bars | 4.2744 |
| exposure | 0.2739 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

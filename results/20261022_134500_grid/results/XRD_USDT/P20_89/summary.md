# EMA Hourly Continuation — XRD/USDT P20_89

**Symbol:** XRD/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.3561 |
| net_win_rate | 0.3766 |
| gross_profit_factor | 0.5622 |
| gross_win_rate | 0.3791 |
| sharpe_ratio | -7.2659 |
| sortino_ratio | -2.7213 |
| max_drawdown | 0.8420 |
| cagr | -0.7382 |
| net_avg_win | 31.4125 |
| net_avg_loss | -53.2823 |
| avg_hold_time_bars | 13.4835 |
| exposure | 0.4416 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

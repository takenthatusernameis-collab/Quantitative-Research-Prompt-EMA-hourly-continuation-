# EMA Hourly Continuation — ELA/USDT P21_34

**Symbol:** ELA/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 661 |
| net_profit_factor | 0.2673 |
| net_win_rate | 0.3480 |
| gross_profit_factor | 0.6358 |
| gross_win_rate | 0.3797 |
| sharpe_ratio | -13.5511 |
| sortino_ratio | -6.7699 |
| max_drawdown | 0.9913 |
| cagr | -0.9682 |
| net_avg_win | 15.7213 |
| net_avg_loss | -31.3852 |
| avg_hold_time_bars | 3.2829 |
| exposure | 0.1808 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

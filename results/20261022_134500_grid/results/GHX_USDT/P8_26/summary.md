# EMA Hourly Continuation — GHX/USDT P8_26

**Symbol:** GHX/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 783 |
| net_profit_factor | 0.2709 |
| net_win_rate | 0.3538 |
| gross_profit_factor | 0.5915 |
| gross_win_rate | 0.3883 |
| sharpe_ratio | -14.2181 |
| sortino_ratio | -7.6194 |
| max_drawdown | 0.9957 |
| cagr | -0.9814 |
| net_avg_win | 13.3565 |
| net_avg_loss | -26.9905 |
| avg_hold_time_bars | 4.4393 |
| exposure | 0.2897 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

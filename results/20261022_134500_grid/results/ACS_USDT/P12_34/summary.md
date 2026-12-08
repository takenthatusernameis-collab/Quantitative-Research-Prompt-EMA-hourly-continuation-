# EMA Hourly Continuation — ACS/USDT P12_34

**Symbol:** ACS/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 805 |
| net_profit_factor | 0.2131 |
| net_win_rate | 0.3081 |
| gross_profit_factor | 0.4736 |
| gross_win_rate | 0.3354 |
| sharpe_ratio | -16.0279 |
| sortino_ratio | -8.7230 |
| max_drawdown | 0.9980 |
| cagr | -0.9886 |
| net_avg_win | 10.8947 |
| net_avg_loss | -22.7670 |
| avg_hold_time_bars | 4.9702 |
| exposure | 0.3307 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

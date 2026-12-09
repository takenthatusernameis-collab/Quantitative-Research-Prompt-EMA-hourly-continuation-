# EMA Hourly Continuation — POLS/USDT P12_26

**Symbol:** POLS/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 833 |
| net_profit_factor | 0.3118 |
| net_win_rate | 0.3253 |
| gross_profit_factor | 0.6714 |
| gross_win_rate | 0.3505 |
| sharpe_ratio | -15.2757 |
| sortino_ratio | -8.5579 |
| max_drawdown | 0.9970 |
| cagr | -0.9852 |
| net_avg_win | 16.6662 |
| net_avg_loss | -25.7747 |
| avg_hold_time_bars | 4.3782 |
| exposure | 0.3039 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TT/USDT P12_200

**Symbol:** TT/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 628 |
| net_profit_factor | 0.4502 |
| net_win_rate | 0.3615 |
| gross_profit_factor | 0.6801 |
| gross_win_rate | 0.3646 |
| sharpe_ratio | -7.0476 |
| sortino_ratio | -2.4659 |
| max_drawdown | 0.9521 |
| cagr | -0.6951 |
| net_avg_win | 34.2631 |
| net_avg_loss | -43.0870 |
| avg_hold_time_bars | 24.0732 |
| exposure | 0.6841 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

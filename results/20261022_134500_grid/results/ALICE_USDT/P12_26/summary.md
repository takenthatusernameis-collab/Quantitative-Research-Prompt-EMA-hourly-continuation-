# EMA Hourly Continuation — ALICE/USDT P12_26

**Symbol:** ALICE/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 749 |
| net_profit_factor | 0.4066 |
| net_win_rate | 0.4032 |
| gross_profit_factor | 0.8252 |
| gross_win_rate | 0.4312 |
| sharpe_ratio | -11.4802 |
| sortino_ratio | -6.0130 |
| max_drawdown | 0.9847 |
| cagr | -0.9514 |
| net_avg_win | 22.3249 |
| net_avg_loss | -37.0987 |
| avg_hold_time_bars | 3.1709 |
| exposure | 0.1979 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

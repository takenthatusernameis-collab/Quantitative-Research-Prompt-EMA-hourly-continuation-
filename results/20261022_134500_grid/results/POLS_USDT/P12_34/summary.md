# EMA Hourly Continuation — POLS/USDT P12_34

**Symbol:** POLS/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 763 |
| net_profit_factor | 0.3548 |
| net_win_rate | 0.3342 |
| gross_profit_factor | 0.6724 |
| gross_win_rate | 0.3499 |
| sharpe_ratio | -13.6123 |
| sortino_ratio | -7.2544 |
| max_drawdown | 0.9922 |
| cagr | -0.9703 |
| net_avg_win | 21.3920 |
| net_avg_loss | -30.2639 |
| avg_hold_time_bars | 5.6606 |
| exposure | 0.3599 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

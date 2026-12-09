# EMA Hourly Continuation — DENT/USDT P12_89

**Symbol:** DENT/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 462 |
| net_profit_factor | 0.4093 |
| net_win_rate | 0.3680 |
| gross_profit_factor | 0.6226 |
| gross_win_rate | 0.3766 |
| sharpe_ratio | -7.7016 |
| sortino_ratio | -3.1397 |
| max_drawdown | 0.8734 |
| cagr | -0.7772 |
| net_avg_win | 35.5409 |
| net_avg_loss | -50.5596 |
| avg_hold_time_bars | 16.0974 |
| exposure | 0.6198 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

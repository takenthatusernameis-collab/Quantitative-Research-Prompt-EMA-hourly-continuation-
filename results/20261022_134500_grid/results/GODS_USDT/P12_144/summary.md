# EMA Hourly Continuation — GODS/USDT P12_144

**Symbol:** GODS/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 272 |
| net_profit_factor | 0.6143 |
| net_win_rate | 0.4743 |
| gross_profit_factor | 0.9482 |
| gross_win_rate | 0.4890 |
| sharpe_ratio | -3.2643 |
| sortino_ratio | -1.0094 |
| max_drawdown | 0.4981 |
| cagr | -0.3920 |
| net_avg_win | 60.9996 |
| net_avg_loss | -89.5811 |
| avg_hold_time_bars | 25.9890 |
| exposure | 0.5891 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

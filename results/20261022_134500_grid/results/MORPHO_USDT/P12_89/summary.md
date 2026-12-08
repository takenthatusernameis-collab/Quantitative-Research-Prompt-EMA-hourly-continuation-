# EMA Hourly Continuation — MORPHO/USDT P12_89

**Symbol:** MORPHO/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.5214 |
| net_win_rate | 0.4386 |
| gross_profit_factor | 0.8154 |
| gross_win_rate | 0.4569 |
| sharpe_ratio | -5.0954 |
| sortino_ratio | -1.8996 |
| max_drawdown | 0.7193 |
| cagr | -0.5942 |
| net_avg_win | 45.9983 |
| net_avg_loss | -68.9311 |
| avg_hold_time_bars | 17.0757 |
| exposure | 0.5450 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

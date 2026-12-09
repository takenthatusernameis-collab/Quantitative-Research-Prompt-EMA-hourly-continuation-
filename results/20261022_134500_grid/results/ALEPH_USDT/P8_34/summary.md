# EMA Hourly Continuation — ALEPH/USDT P8_34

**Symbol:** ALEPH/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 600 |
| net_profit_factor | 0.4239 |
| net_win_rate | 0.4317 |
| gross_profit_factor | 0.7846 |
| gross_win_rate | 0.4567 |
| sharpe_ratio | -8.6312 |
| sortino_ratio | -4.0102 |
| max_drawdown | 0.9378 |
| cagr | -0.8666 |
| net_avg_win | 26.6065 |
| net_avg_loss | -47.6770 |
| avg_hold_time_bars | 6.5550 |
| exposure | 0.3277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

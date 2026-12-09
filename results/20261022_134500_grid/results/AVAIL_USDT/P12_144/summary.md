# EMA Hourly Continuation — AVAIL/USDT P12_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.4071 |
| net_win_rate | 0.3835 |
| gross_profit_factor | 0.6087 |
| gross_win_rate | 0.3920 |
| sharpe_ratio | -6.5723 |
| sortino_ratio | -2.3340 |
| max_drawdown | 0.8048 |
| cagr | -0.6769 |
| net_avg_win | 40.0408 |
| net_avg_loss | -61.1881 |
| avg_hold_time_bars | 20.5881 |
| exposure | 0.6039 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

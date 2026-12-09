# EMA Hourly Continuation — HFT/USDT P12_144

**Symbol:** HFT/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 340 |
| net_profit_factor | 0.7414 |
| net_win_rate | 0.5029 |
| gross_profit_factor | 1.0571 |
| gross_win_rate | 0.5059 |
| sharpe_ratio | -2.4060 |
| sortino_ratio | -0.8422 |
| max_drawdown | 0.4520 |
| cagr | -0.3305 |
| net_avg_win | 71.3304 |
| net_avg_loss | -97.3440 |
| avg_hold_time_bars | 22.3794 |
| exposure | 0.6289 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

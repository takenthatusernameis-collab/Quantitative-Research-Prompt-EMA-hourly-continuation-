# EMA Hourly Continuation — HFT/USDT P50_144

**Symbol:** HFT/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.6419 |
| net_win_rate | 0.4643 |
| gross_profit_factor | 0.9084 |
| gross_win_rate | 0.4675 |
| sharpe_ratio | -3.3766 |
| sortino_ratio | -1.1289 |
| max_drawdown | 0.5319 |
| cagr | -0.4108 |
| net_avg_win | 64.9677 |
| net_avg_loss | -87.7182 |
| avg_hold_time_bars | 11.2338 |
| exposure | 0.2860 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

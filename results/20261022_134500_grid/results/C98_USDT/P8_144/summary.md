# EMA Hourly Continuation — C98/USDT P8_144

**Symbol:** C98/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 202 |
| net_profit_factor | 0.6226 |
| net_win_rate | 0.4752 |
| gross_profit_factor | 0.8939 |
| gross_win_rate | 0.4802 |
| sharpe_ratio | -2.5962 |
| sortino_ratio | -0.7036 |
| max_drawdown | 0.3925 |
| cagr | -0.2829 |
| net_avg_win | 62.8907 |
| net_avg_loss | -91.4768 |
| avg_hold_time_bars | 47.9356 |
| exposure | 0.8069 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

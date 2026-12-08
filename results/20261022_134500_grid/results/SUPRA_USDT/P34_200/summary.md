# EMA Hourly Continuation — SUPRA/USDT P34_200

**Symbol:** SUPRA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 321 |
| net_profit_factor | 0.5923 |
| net_win_rate | 0.4206 |
| gross_profit_factor | 0.7767 |
| gross_win_rate | 0.4237 |
| sharpe_ratio | -4.3307 |
| sortino_ratio | -1.4799 |
| max_drawdown | 0.6235 |
| cagr | -0.4981 |
| net_avg_win | 65.7573 |
| net_avg_loss | -80.5795 |
| avg_hold_time_bars | 15.2305 |
| exposure | 0.4074 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

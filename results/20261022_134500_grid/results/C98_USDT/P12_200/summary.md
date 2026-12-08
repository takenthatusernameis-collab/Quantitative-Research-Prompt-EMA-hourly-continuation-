# EMA Hourly Continuation — C98/USDT P12_200

**Symbol:** C98/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 178 |
| net_profit_factor | 0.6952 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0303 |
| gross_win_rate | 0.5112 |
| sharpe_ratio | -1.9176 |
| sortino_ratio | -0.4866 |
| max_drawdown | 0.3127 |
| cagr | -0.2092 |
| net_avg_win | 70.4487 |
| net_avg_loss | -101.3418 |
| avg_hold_time_bars | 52.3090 |
| exposure | 0.7759 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

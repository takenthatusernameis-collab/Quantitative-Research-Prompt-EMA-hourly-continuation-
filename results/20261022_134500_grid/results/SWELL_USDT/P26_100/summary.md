# EMA Hourly Continuation — SWELL/USDT P26_100

**Symbol:** SWELL/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.5417 |
| net_win_rate | 0.4177 |
| gross_profit_factor | 0.8098 |
| gross_win_rate | 0.4296 |
| sharpe_ratio | -5.9750 |
| sortino_ratio | -2.3332 |
| max_drawdown | 0.7985 |
| cagr | -0.6702 |
| net_avg_win | 52.7693 |
| net_avg_loss | -69.8631 |
| avg_hold_time_bars | 9.6993 |
| exposure | 0.3387 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

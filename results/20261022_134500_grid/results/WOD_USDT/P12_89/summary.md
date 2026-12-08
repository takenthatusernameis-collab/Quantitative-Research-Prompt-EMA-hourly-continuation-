# EMA Hourly Continuation — WOD/USDT P12_89

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.4057 |
| net_win_rate | 0.4136 |
| gross_profit_factor | 0.7946 |
| gross_win_rate | 0.4380 |
| sharpe_ratio | -6.6944 |
| sortino_ratio | -2.5263 |
| max_drawdown | 0.8352 |
| cagr | -0.7282 |
| net_avg_win | 33.4197 |
| net_avg_loss | -58.1007 |
| avg_hold_time_bars | 15.1436 |
| exposure | 0.5187 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

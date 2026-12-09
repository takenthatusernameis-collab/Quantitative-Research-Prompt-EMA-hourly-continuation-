# EMA Hourly Continuation — KLV/USDT P12_144

**Symbol:** KLV/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 218 |
| net_profit_factor | 0.6007 |
| net_win_rate | 0.4771 |
| gross_profit_factor | 0.8668 |
| gross_win_rate | 0.4771 |
| sharpe_ratio | -2.8181 |
| sortino_ratio | -0.7934 |
| max_drawdown | 0.4452 |
| cagr | -0.3164 |
| net_avg_win | 58.7416 |
| net_avg_loss | -89.2108 |
| avg_hold_time_bars | 38.9587 |
| exposure | 0.7077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — KRL/USDT P8_100

**Symbol:** KRL/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 177 |
| net_profit_factor | 0.4671 |
| net_win_rate | 0.4915 |
| gross_profit_factor | 1.2049 |
| gross_win_rate | 0.5367 |
| sharpe_ratio | -4.2304 |
| sortino_ratio | -1.0428 |
| max_drawdown | 0.5798 |
| cagr | -0.4302 |
| net_avg_win | 54.1129 |
| net_avg_loss | -111.9967 |
| avg_hold_time_bars | 47.5763 |
| exposure | 0.7017 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

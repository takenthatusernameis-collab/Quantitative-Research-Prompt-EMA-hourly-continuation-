# EMA Hourly Continuation — ORDER/USDT P34_200

**Symbol:** ORDER/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 197 |
| net_profit_factor | 0.7023 |
| net_win_rate | 0.4924 |
| gross_profit_factor | 0.9933 |
| gross_win_rate | 0.5025 |
| sharpe_ratio | -1.9269 |
| sortino_ratio | -0.5129 |
| max_drawdown | 0.3479 |
| cagr | -0.2173 |
| net_avg_win | 69.3263 |
| net_avg_loss | -95.7560 |
| avg_hold_time_bars | 31.9543 |
| exposure | 0.5246 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

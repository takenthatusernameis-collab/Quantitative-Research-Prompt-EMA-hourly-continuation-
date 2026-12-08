# EMA Hourly Continuation — TLM/USDT P34_89

**Symbol:** TLM/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.4806 |
| net_win_rate | 0.4175 |
| gross_profit_factor | 0.8251 |
| gross_win_rate | 0.4400 |
| sharpe_ratio | -6.6898 |
| sortino_ratio | -2.5620 |
| max_drawdown | 0.8172 |
| cagr | -0.7055 |
| net_avg_win | 45.1702 |
| net_avg_loss | -67.3592 |
| avg_hold_time_bars | 6.8050 |
| exposure | 0.2250 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

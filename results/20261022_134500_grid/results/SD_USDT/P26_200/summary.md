# EMA Hourly Continuation — SD/USDT P26_200

**Symbol:** SD/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 286 |
| net_profit_factor | 0.5105 |
| net_win_rate | 0.4126 |
| gross_profit_factor | 0.7171 |
| gross_win_rate | 0.4196 |
| sharpe_ratio | -4.6241 |
| sortino_ratio | -1.4732 |
| max_drawdown | 0.6424 |
| cagr | -0.5057 |
| net_avg_win | 54.9781 |
| net_avg_loss | -75.6424 |
| avg_hold_time_bars | 20.3706 |
| exposure | 0.4816 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — C98/USDT P55_144

**Symbol:** C98/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.6091 |
| net_win_rate | 0.4885 |
| gross_profit_factor | 0.9586 |
| gross_win_rate | 0.4924 |
| sharpe_ratio | -3.2049 |
| sortino_ratio | -0.9865 |
| max_drawdown | 0.4881 |
| cagr | -0.3771 |
| net_avg_win | 58.0837 |
| net_avg_loss | -91.0872 |
| avg_hold_time_bars | 14.6603 |
| exposure | 0.3201 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

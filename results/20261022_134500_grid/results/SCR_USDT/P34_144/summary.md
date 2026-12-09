# EMA Hourly Continuation — SCR/USDT P34_144

**Symbol:** SCR/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.7114 |
| net_win_rate | 0.5065 |
| gross_profit_factor | 1.0298 |
| gross_win_rate | 0.5097 |
| sharpe_ratio | -2.4842 |
| sortino_ratio | -0.8397 |
| max_drawdown | 0.4415 |
| cagr | -0.3274 |
| net_avg_win | 65.8142 |
| net_avg_loss | -94.9300 |
| avg_hold_time_bars | 14.8935 |
| exposure | 0.3847 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

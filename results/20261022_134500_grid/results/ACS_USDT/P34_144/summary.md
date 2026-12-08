# EMA Hourly Continuation — ACS/USDT P34_144

**Symbol:** ACS/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 396 |
| net_profit_factor | 0.2670 |
| net_win_rate | 0.3283 |
| gross_profit_factor | 0.4297 |
| gross_win_rate | 0.3333 |
| sharpe_ratio | -9.4863 |
| sortino_ratio | -3.5693 |
| max_drawdown | 0.9162 |
| cagr | -0.8339 |
| net_avg_win | 25.6672 |
| net_avg_loss | -46.9880 |
| avg_hold_time_bars | 12.9015 |
| exposure | 0.4223 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

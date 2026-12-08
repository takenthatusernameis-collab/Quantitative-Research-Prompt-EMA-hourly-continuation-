# EMA Hourly Continuation — F/USDT P34_55

**Symbol:** F/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 466 |
| net_profit_factor | 0.4039 |
| net_win_rate | 0.4227 |
| gross_profit_factor | 0.8238 |
| gross_win_rate | 0.4549 |
| sharpe_ratio | -8.5975 |
| sortino_ratio | -3.5609 |
| max_drawdown | 0.9142 |
| cagr | -0.8325 |
| net_avg_win | 31.4167 |
| net_avg_loss | -56.9661 |
| avg_hold_time_bars | 5.9227 |
| exposure | 0.2300 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

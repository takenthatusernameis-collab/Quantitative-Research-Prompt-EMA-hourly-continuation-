# EMA Hourly Continuation — LRC/USDT P100_144

**Symbol:** LRC/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.4052 |
| net_win_rate | 0.4038 |
| gross_profit_factor | 0.8673 |
| gross_win_rate | 0.4353 |
| sharpe_ratio | -7.0492 |
| sortino_ratio | -2.4091 |
| max_drawdown | 0.8103 |
| cagr | -0.7009 |
| net_avg_win | 43.0230 |
| net_avg_loss | -71.9170 |
| avg_hold_time_bars | 4.4479 |
| exposure | 0.1175 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

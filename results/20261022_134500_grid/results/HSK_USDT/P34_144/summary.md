# EMA Hourly Continuation — HSK/USDT P34_144

**Symbol:** HSK/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 254 |
| net_profit_factor | 0.4226 |
| net_win_rate | 0.4094 |
| gross_profit_factor | 0.7131 |
| gross_win_rate | 0.4173 |
| sharpe_ratio | -5.8457 |
| sortino_ratio | -1.7432 |
| max_drawdown | 0.7152 |
| cagr | -0.5888 |
| net_avg_win | 49.7493 |
| net_avg_loss | -81.6172 |
| avg_hold_time_bars | 18.0433 |
| exposure | 0.3789 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

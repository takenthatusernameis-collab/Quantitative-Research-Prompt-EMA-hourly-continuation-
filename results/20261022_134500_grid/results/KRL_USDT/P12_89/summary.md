# EMA Hourly Continuation — KRL/USDT P12_89

**Symbol:** KRL/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 214 |
| net_profit_factor | 0.4162 |
| net_win_rate | 0.4720 |
| gross_profit_factor | 1.0977 |
| gross_win_rate | 0.5234 |
| sharpe_ratio | -5.0448 |
| sortino_ratio | -1.3862 |
| max_drawdown | 0.6597 |
| cagr | -0.5169 |
| net_avg_win | 44.5239 |
| net_avg_loss | -95.6269 |
| avg_hold_time_bars | 31.6121 |
| exposure | 0.5637 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

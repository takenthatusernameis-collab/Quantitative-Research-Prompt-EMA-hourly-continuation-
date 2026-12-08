# EMA Hourly Continuation — NPC/USDT P21_144

**Symbol:** NPC/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 302 |
| net_profit_factor | 0.6500 |
| net_win_rate | 0.4636 |
| gross_profit_factor | 0.8445 |
| gross_win_rate | 0.4636 |
| sharpe_ratio | -3.0711 |
| sortino_ratio | -1.0149 |
| max_drawdown | 0.5205 |
| cagr | -0.3852 |
| net_avg_win | 64.5117 |
| net_avg_loss | -85.7749 |
| avg_hold_time_bars | 17.0099 |
| exposure | 0.4281 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

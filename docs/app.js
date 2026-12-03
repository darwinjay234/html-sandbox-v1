'use strict';
// SPY & Gold Signals dashboard. Python precomputes everything into JSON on the `data` branch;
// this file only fetches it (manifest, 1m bars CSV, day bundle) and draws it. Plain script, no build step.

const LWC = window.LightweightCharts;
const TZ = { ET: 'America/New_York', PH: 'Asia/Manila' };
const STORE_KEY = 'dash.v1';
const POLL_MS = 5 * 60 * 1000;
const COLORS = {
  up: '#26a69a', down: '#ef5350', vwap: '#2962ff', emaFast: '#ff9800', emaSlow: '#ab47bc',
  entry: '#2962ff', exit: '#9598a1', open: '#9598a1',
};
const THEMES = {
  dark: { bg: '#131722', text: '#d1d4dc', grid: '#1e222d', level: '#f5c542', channel: '#ffffff' },
  light: { bg: '#ffffff', text: '#131722', grid: '#eef0f4', level: '#b8860b', channel: '#1f2328' },
};
const DATA_BASE = dataBase();

// ----- state -----------------------------------------------------------------------------------------
const state = loadState();
let selectedTradeId = null;   // set by clicking a recent trade; not saved
let manifest = null;          // dashboard/manifest.json
let bars = [];                // 1m bars of the chart day
let bundle = null;            // dashboard/days/<SYM>/<date>.json (null if missing)
let displayed = [];           // bars at the chosen timeframe
let chart = null;
let mainSeries = null;
let seriesList = [];
let overlays = [];            // [{label, color, values: Map(time -> value)}] for the legend
let channelLabel = '';
let lastRangeKey = '';
let lastPoll = 0;

function dataBase() {
  // ?data=<url> overrides (local preview); on <owner>.github.io/<repo>/ read that repo's data branch.
  const param = new URLSearchParams(location.search).get('data');
  if (param) return param.endsWith('/') ? param : param + '/';
  if (location.hostname.endsWith('.github.io')) {
    const owner = location.hostname.replace('.github.io', '');
    const repo = location.pathname.split('/')[1];
    if (repo) return `https://raw.githubusercontent.com/${owner}/${repo}/data/`;
  }
  return 'https://raw.githubusercontent.com/darwinjay234/html-sandbox-v1/data/';
}

function loadState() {
  const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  const defaults = {
    symbol: 'SPY', date: '', tf: 5, style: 'candles', tz: 'ET', account: 'both', theme: prefersDark ? 'dark' : 'light',
    show: { levels: true, trades: true, vwap: true, channel: false, ema: false },
  };
  try {
    const saved = JSON.parse(localStorage.getItem(STORE_KEY) || '{}');
    return { ...defaults, ...saved, show: { ...defaults.show, ...(saved.show || {}) } };
  } catch (err) {
    return defaults;
  }
}

function saveState() {
  try {
    localStorage.setItem(STORE_KEY, JSON.stringify(state));
  } catch (err) {
    // private mode or storage disabled: settings just are not remembered
  }
}

// ----- fetching --------------------------------------------------------------------------------------
async function getText(path) {
  // no-cache revalidates with GitHub; its CDN still caches for up to 5 minutes.
  const res = await fetch(DATA_BASE + path, { cache: 'no-cache' });
  if (res.status === 404) return null;
  if (res.status === 429) throw new Error('GitHub rate limit, retry in a few minutes');
  if (!res.ok) throw new Error(`Could not load ${path} (HTTP ${res.status})`);
  return res.text();
}

async function getJSON(path) {
  const text = await getText(path);
  return text === null ? null : JSON.parse(text);
}

function showBanner(text) {
  const banner = document.getElementById('banner');
  banner.textContent = text || '';
  banner.hidden = !text;
}

function showNote(text) {
  const note = document.getElementById('chart-note');
  note.textContent = text || '';
  note.hidden = !text;
}

// ----- bars ------------------------------------------------------------------------------------------
function parseBars(csv) {
  const lines = csv.trim().split(/\r?\n/);
  const header = lines.shift().split(',');
  const col = (name) => header.indexOf(name);
  const idx = { ts: col('ts'), open: col('open'), high: col('high'), low: col('low'), close: col('close'), volume: col('volume') };
  const out = [];
  for (const line of lines) {
    const cells = line.split(',');
    const bar = {
      time: Number(cells[idx.ts]), open: Number(cells[idx.open]), high: Number(cells[idx.high]),
      low: Number(cells[idx.low]), close: Number(cells[idx.close]), volume: Number(cells[idx.volume]) || 0,
    };
    if ([bar.time, bar.open, bar.high, bar.low, bar.close].every(Number.isFinite)) out.push(bar);
  }
  return out.sort((a, b) => a.time - b.time);
}

function aggregate(rows, minutes) {
  // Buckets aligned to epoch like the engine: start = t - t % size; O first, H max, L min, C last.
  if (minutes === 1) return rows;
  const size = minutes * 60;
  const out = [];
  for (const bar of rows) {
    const start = bar.time - (bar.time % size);
    const last = out[out.length - 1];
    if (last && last.time === start) {
      last.high = Math.max(last.high, bar.high);
      last.low = Math.min(last.low, bar.low);
      last.close = bar.close;
      last.volume += bar.volume;
    } else {
      out.push({ ...bar, time: start });
    }
  }
  return out;
}

function atBar(ts) {
  // Time of the last displayed bar at or before ts (binary search); null if ts is before the first bar.
  let lo = 0;
  let hi = displayed.length - 1;
  let found = null;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (displayed[mid].time <= ts) {
      found = displayed[mid].time;
      lo = mid + 1;
    } else {
      hi = mid - 1;
    }
  }
  return found;
}

function uniq(points) {
  // Keep the last point per time (the chart needs strictly increasing times).
  const byTime = new Map();
  for (const p of points) if (p.time !== null && p.value !== null && Number.isFinite(p.value)) byTime.set(p.time, p);
  return [...byTime.values()].sort((a, b) => a.time - b.time);
}

// ----- time formatting -------------------------------------------------------------------------------
const formatters = {};
const ET_DATE = new Intl.DateTimeFormat('en-CA', { timeZone: TZ.ET, year: 'numeric', month: '2-digit', day: '2-digit' });

function formatter(kind) {
  const key = kind + state.tz;
  if (!formatters[key]) {
    const options = kind === 'time'
      ? { timeZone: TZ[state.tz], hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }
      : { timeZone: TZ[state.tz], month: 'short', day: 'numeric' };
    formatters[key] = new Intl.DateTimeFormat('en-US', options);
  }
  return formatters[key];
}

function fmtTime(ts) {
  return formatter('time').format(new Date(ts * 1000));
}

function fmtDate(ts) {
  return formatter('date').format(new Date(ts * 1000));
}

function fmtDateTime(ts) {
  return ts == null ? '–' : `${fmtDate(ts)} ${fmtTime(ts)}`;
}

function etDate(ts) {
  return ET_DATE.format(new Date(ts * 1000));   // YYYY-MM-DD
}

function isMarketHours() {
  // ET weekdays 08:00-16:30 (gold window opens 08:20, SPY closes 16:00).
  const parts = new Intl.DateTimeFormat('en-US', { timeZone: TZ.ET, weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
    .formatToParts(new Date());
  const get = (type) => parts.find((p) => p.type === type).value;
  const minutes = Number(get('hour')) * 60 + Number(get('minute'));
  return !['Sat', 'Sun'].includes(get('weekday')) && minutes >= 8 * 60 && minutes <= 16 * 60 + 30;
}

// ----- number formatting -----------------------------------------------------------------------------
function fmtNum(value, digits = 2) {
  if (value === null || value === undefined) return '–';
  if (typeof value === 'string') return value;   // "inf" / "-inf" from Python
  return Number(value).toLocaleString('en-US', { minimumFractionDigits: digits, maximumFractionDigits: digits });
}

function fmtPct(value, digits = 1) {
  return value === null || value === undefined ? '–' : `${(value * 100).toFixed(digits)}%`;
}

function signClass(value) {
  return typeof value === 'number' ? (value > 0 ? 'pos' : value < 0 ? 'neg' : '') : '';
}

// ----- accounts --------------------------------------------------------------------------------------
function normalizeManifest(m) {
  // Schema 1 (one long-only ledger): wrap it as the "careful" account so the rest of the page sees schema 2.
  if ((m.schema || 1) >= 2) return m;
  const out = { ...m, schema: 2, min_fee_scenario_php: null };
  out.accounts = [{ name: 'careful', label: 'Careful', tag: '', sides: ['LONG'], regime_gate: true,
    entry_scores: [m.labels.buy_score], max_entries_per_day: null, max_losses_per_day: null, min_fee_php: null }];
  out.symbols = {};
  for (const [symbol, info] of Object.entries(m.symbols)) {
    const st = info.status;
    const position = st.position ? { ...st.position, side: 'LONG' } : null;
    out.symbols[symbol] = { ...info, last_close: st.last_close, asof_ts: st.asof_ts,
      status: { careful: { ...st, losses_today: 0, position } } };
  }
  out.stats = m.stats.map((r) => ({ account: 'careful', ...r }));
  out.recent_trades = m.recent_trades.map((t) => ({ account: 'careful', side: 'LONG', ...t }));
  return out;
}

function acct(row) {
  return row.account || 'careful';   // rows written before accounts existed
}

function sideOf(row) {
  return row.side || 'LONG';
}

function accountInfo(name) {
  return (manifest && manifest.accounts.find((a) => a.name === name)) || { name, label: name, tag: '', sides: ['LONG'] };
}

function shown(name) {
  return state.account === 'both' || state.account === name;
}

function shownAccounts() {
  return manifest ? manifest.accounts.filter((a) => shown(a.name)) : [];
}

function tagPrefix(row) {
  const tag = accountInfo(acct(row)).tag;
  return tag ? `${tag} ` : '';
}

// ----- chart -----------------------------------------------------------------------------------------
function createChartOnce() {
  chart = LWC.createChart(document.getElementById('chart'), {
    autoSize: true,
    rightPriceScale: { borderVisible: false },
    timeScale: { borderVisible: false },
    crosshair: { mode: LWC.CrosshairMode.Normal },
  });
  chart.subscribeCrosshairMove((param) => updateLegend(param.time));
  applyTheme();
}

function applyTheme() {
  const theme = THEMES[state.theme];
  document.documentElement.dataset.theme = state.theme;
  chart.applyOptions({
    layout: { background: { type: LWC.ColorType.Solid, color: theme.bg }, textColor: theme.text },
    grid: { vertLines: { color: theme.grid }, horzLines: { color: theme.grid } },
  });
}

function applyTimeFormat() {
  // Passing fresh functions makes the chart redraw its axis after a time zone change.
  chart.applyOptions({
    timeScale: {
      timeVisible: true,
      secondsVisible: false,
      tickMarkFormatter: (t, type) => (type <= 2 ? fmtDate(t) : fmtTime(t)),
    },
    localization: { timeFormatter: (t) => `${fmtDate(t)} ${fmtTime(t)} ${state.tz}` },
  });
}

function addLine(points, options, label) {
  const series = chart.addSeries(LWC.LineSeries, { priceLineVisible: false, crosshairMarkerVisible: false, ...options });
  const data = uniq(points);
  series.setData(data);
  seriesList.push(series);
  if (label) overlays.push({ label, color: options.color, values: new Map(data.map((p) => [p.time, p.value])) });
  return series;
}

function addMainSeries() {
  if (state.style === 'baseline') {
    const base = bars[0].open;   // first 1m open of the day
    const series = chart.addSeries(LWC.BaselineSeries, {
      baseValue: { type: 'price', price: base },
      topLineColor: COLORS.up, topFillColor1: 'rgba(38,166,154,0.28)', topFillColor2: 'rgba(38,166,154,0.05)',
      bottomLineColor: COLORS.down, bottomFillColor1: 'rgba(239,83,80,0.05)', bottomFillColor2: 'rgba(239,83,80,0.28)',
    });
    series.setData(displayed.map((b) => ({ time: b.time, value: b.close })));
    series.createPriceLine({ price: base, color: COLORS.open, lineWidth: 1, lineStyle: LWC.LineStyle.Dotted, axisLabelVisible: true, title: 'Open' });
    return series;
  }
  const series = chart.addSeries(LWC.CandlestickSeries, {
    upColor: COLORS.up, downColor: COLORS.down, wickUpColor: COLORS.up, wickDownColor: COLORS.down, borderVisible: false,
  });
  series.setData(displayed.map((b) => ({ time: b.time, open: b.open, high: b.high, low: b.low, close: b.close })));
  return series;
}

function addIndicators() {
  const ind = bundle.indicators;
  const point = (values, i) => ({ time: atBar(state.tf === 1 ? ind.t[i] + 240 : ind.t[i]), value: values[i] });
  const line = (values) => ind.t.map((_, i) => point(values, i));
  if (state.show.vwap) addLine(line(ind.vwap), { color: COLORS.vwap, lineWidth: 2 }, 'VWAP');
  if (state.show.ema) {
    addLine(line(ind.ema_fast), { color: COLORS.emaFast, lineWidth: 1 }, `EMA${manifest.labels.ema_fast}`);
    addLine(line(ind.ema_slow), { color: COLORS.emaSlow, lineWidth: 1 }, `EMA${manifest.labels.ema_slow}`);
  }
}

function addChannel() {
  const ch = bundle.channel;
  if (!state.show.channel || !ch) return;
  const color = THEMES[state.theme].channel;
  const t1 = atBar(ch.t1);
  const t2 = atBar(ch.t2);
  const two = (pair) => [{ time: t1, value: pair[0] }, { time: t2, value: pair[1] }];
  const options = { color, lineWidth: 1, lastValueVisible: false };
  addLine(two(ch.upper), options);
  addLine(two(ch.lower), options);
  addLine(two(ch.mid), { ...options, lineStyle: LWC.LineStyle.Dashed });
  const arrow = { up: '↑', down: '↓', flat: '→' }[ch.direction] || '';
  channelLabel = `Channel ${arrow} r² ${ch.r2.toFixed(2)}`;
}

function addLevels() {
  if (!state.show.levels) return;
  const color = THEMES[state.theme].level;
  for (const item of bundle.levels.items) {
    mainSeries.createPriceLine({
      price: item.price, color, lineWidth: item.touches >= 3 ? 2 : 1, lineStyle: LWC.LineStyle.Solid,
      axisLabelVisible: true, title: `${item.kind}${item.touches}`,
    });
  }
}

function openPositionsToday() {
  // [{account, pos}] for the shown accounts whose open position was entered on the chart day.
  const info = manifest && manifest.symbols[state.symbol];
  if (!info) return [];
  return shownAccounts()
    .map((a) => ({ account: a.name, pos: info.status[a.name] ? info.status[a.name].position : null }))
    .filter((o) => o.pos && etDate(o.pos.entry_ts) === state.date);
}

function entryMarker(row, time, suffix) {
  // LONG entries: green arrow up below the bar; SHORT entries: red arrow down above it.
  const long = sideOf(row) === 'LONG';
  return { time, position: long ? 'belowBar' : 'aboveBar', shape: long ? 'arrowUp' : 'arrowDown',
    color: long ? COLORS.up : COLORS.down, text: `${tagPrefix(row)}${long ? 'BUY' : 'SHORT'}${suffix}` };
}

function exitMarker(t, time) {
  const long = sideOf(t) === 'LONG';
  return { time, position: long ? 'aboveBar' : 'belowBar', shape: long ? 'arrowDown' : 'arrowUp',
    color: long ? COLORS.down : COLORS.up, text: `${tagPrefix(t)}${t.exit_reason} ${t.r_multiple.toFixed(2)}R` };
}

function addTrades() {
  if (!state.show.trades) return;
  const trades = (bundle ? bundle.trades : []).filter((t) => shown(acct(t)));
  const open = openPositionsToday();
  const markers = [];
  for (const t of trades) {
    if (etDate(t.entry_ts) === state.date && atBar(t.entry_ts) !== null) markers.push(entryMarker(t, atBar(t.entry_ts), ''));
    if (etDate(t.exit_ts) === state.date && atBar(t.exit_ts) !== null) markers.push(exitMarker(t, atBar(t.exit_ts)));
  }
  for (const o of open) {
    if (atBar(o.pos.entry_ts) !== null) markers.push(entryMarker({ ...o.pos, account: o.account }, atBar(o.pos.entry_ts), ' (open)'));
  }
  markers.sort((a, b) => a.time - b.time);
  LWC.createSeriesMarkers(mainSeries, markers);

  // Price lines for one trade: the clicked one, else an open position from today, else the day's last trade.
  const line = (price, color, style, title) => mainSeries.createPriceLine({ price, color, lineWidth: 1, lineStyle: style, axisLabelVisible: true, title });
  const selected = trades.find((t) => t.trade_id === selectedTradeId);
  const pos = open.length ? open[0].pos : null;
  const closed = selected || (pos ? null : trades[trades.length - 1]);
  if (closed) {
    line(closed.entry_fill, COLORS.entry, LWC.LineStyle.Solid, 'Entry');
    line(closed.stop0, COLORS.down, LWC.LineStyle.Dashed, 'Stop');
    if (closed.tp !== null) line(closed.tp, COLORS.up, LWC.LineStyle.Dashed, 'Target');
    line(closed.exit_fill, COLORS.exit, LWC.LineStyle.Dotted, 'Exit');
  } else if (pos) {
    line(pos.entry_fill, COLORS.entry, LWC.LineStyle.Solid, 'Entry');
    line(pos.stop, COLORS.down, LWC.LineStyle.Dashed, pos.breakeven ? 'Trail' : 'Stop');
    if (pos.tp !== null) line(pos.tp, COLORS.up, LWC.LineStyle.Dashed, 'Target');
  }
}

function render() {
  // Keep the zoom when only overlays/style change; reset it for a new symbol, day or timeframe.
  const key = `${state.symbol}|${state.date}|${state.tf}`;
  const range = key === lastRangeKey ? chart.timeScale().getVisibleLogicalRange() : null;
  lastRangeKey = key;
  for (const series of seriesList) chart.removeSeries(series);
  seriesList = [];
  overlays = [];
  channelLabel = '';
  mainSeries = null;
  applyTimeFormat();
  displayed = aggregate(bars, state.tf);
  if (!displayed.length) {
    updateLegend();
    return;
  }
  mainSeries = addMainSeries();
  seriesList.push(mainSeries);
  if (bundle) {
    addIndicators();
    addChannel();
    addLevels();
  }
  addTrades();
  if (range) chart.timeScale().setVisibleLogicalRange(range);
  else chart.timeScale().fitContent();
  updateLegend();
}

function updateLegend(time) {
  const legend = document.getElementById('legend');
  legend.replaceChildren();
  const add = (text, color) => {
    const span = document.createElement('span');
    span.textContent = text;
    if (color) span.style.color = color;
    legend.appendChild(span);
  };
  add(`${state.symbol} ${state.tf}m`);
  if (!displayed.length) return;
  const bar = (time !== undefined && displayed.find((b) => b.time === time)) || displayed[displayed.length - 1];
  add(`O ${fmtNum(bar.open)} H ${fmtNum(bar.high)} L ${fmtNum(bar.low)} C ${fmtNum(bar.close)}`, bar.close >= bar.open ? COLORS.up : COLORS.down);
  for (const o of overlays) {
    let value = o.values.get(bar.time);
    if (value === undefined && time === undefined) value = [...o.values.values()].pop();
    if (value !== undefined) add(`${o.label} ${fmtNum(value)}`, o.color);
  }
  if (channelLabel) add(channelLabel);
}

// ----- panels (textContent only, never innerHTML with data) ------------------------------------------
function el(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined && text !== null) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function makeTable(headers, rows, onClick) {
  // rows: [{cells: [text or {text, cls}], selected, data}]
  const wrap = el('div', null, 'table-wrap');
  const table = el('table');
  const head = el('tr');
  headers.forEach((h) => head.appendChild(el('th', h)));
  table.appendChild(el('thead')).appendChild(head);
  const body = table.appendChild(el('tbody'));
  for (const row of rows) {
    const tr = el('tr', null, [onClick ? 'clickable' : '', row.selected ? 'selected' : ''].join(' ').trim());
    for (const cell of row.cells) tr.appendChild(typeof cell === 'object' && cell !== null ? el('td', cell.text, cell.cls) : el('td', cell));
    if (onClick) tr.addEventListener('click', () => onClick(row.data));
    body.appendChild(tr);
  }
  wrap.appendChild(table);
  return wrap;
}

function renderHeader() {
  const asof = document.getElementById('asof');
  if (!manifest) return;
  const minutes = Math.max(0, Math.round((Date.now() / 1000 - manifest.generated_ts) / 60));
  asof.textContent = `updated ${fmtTime(manifest.generated_ts)} ${state.tz}, ${minutes} min ago`;
}

function cardRow(card, label, value, cls) {
  const row = el('div', null, 'row');
  row.appendChild(el('span', label));
  row.appendChild(typeof value === 'string' ? el('span', value, cls) : value);
  card.appendChild(row);
}

function renderStatus() {
  const box = document.getElementById('status');
  box.replaceChildren();
  const start = manifest.starting_equity_php_per_symbol;
  for (const [symbol, info] of Object.entries(manifest.symbols)) {
    for (const account of shownAccounts()) {
      const st = info.status[account.name];
      if (st) box.appendChild(statusCard(symbol, info, account, st, account.start_php || start));
    }
  }
}

function venueRows(card, symbol, info, account, pos) {
  // Coins.ph account: the last logged order-book quote and how it compares with this symbol's chart.
  const name = account.venue.name;
  const q = info.venue;
  if (q) {
    cardRow(card, name, `bid ${fmtNum(q.bid, 1)} / ask ${fmtNum(q.ask, 1)} PHP (spread ${fmtNum(q.spread_bps, 1)} bp) at ${fmtTime(q.ts)}`);
    const basis = q.basis_bps === null ? '' : `, basis ${(q.basis_bps / 100).toFixed(1)}% (median today)`;
    cardRow(card, `vs ${symbol} chart`, `≈ $${fmtNum(q.usd)} at USD/PHP ${fmtNum(q.fx_rate, 3)}${basis}`);
  } else {
    cardRow(card, name, 'no quote logged yet');
  }
  if (pos && pos.venue) {
    cardRow(card, 'Position', `long ${fmtNum(pos.venue.qty, 6)} XAUT @ PHP ${fmtNum(pos.venue.entry_php, 1)} (${pos.venue.src})`);
  }
}

function statusCard(symbol, info, account, st, start) {
  // One card per symbol x account, e.g. "SPY · Active".
  const sig = st.last_signal;
  const twoSided = account.sides.includes('SHORT');
  const card = el('div', null, 'card');
  // A venue account's other symbols (SPY on Coins.ph) are not on the venue: their fills are simulated.
  const onVenue = account.venue && account.venue.instrument === symbol;
  const simulated = account.venue && !onVenue;
  card.appendChild(el('h3', `${symbol} · ${account.label}${simulated ? ' (simulated)' : ''}`));
  cardRow(card, 'Last close', info.last_close === null ? '–' : `${fmtNum(info.last_close)} at ${fmtDateTime(info.asof_ts)}`);
  if (sig) {
    const regime = el('span');
    regime.appendChild(el('span', sig.regime_on ? 'ON' : 'OFF', `badge ${sig.regime_on ? 'on' : 'off'}`));
    regime.appendChild(document.createTextNode(` ${fmtNum(sig.pct_vs_sma)}% vs SMA200${account.regime_gate === false ? ' (info only)' : ''}`));
    cardRow(card, 'Regime', regime);
    const score = twoSided
      ? `L ${sig.score_long} / S ${sig.score_short} · min ${sig.threshold} · ${sig.action}`
      : `${sig.score}/10 · ${sig.bias} · ${sig.action}`;
    cardRow(card, 'Score', score);
    if (sig.failed_gates) cardRow(card, 'Failed gates', `${twoSided ? sideOf(sig) + ': ' : ''}${sig.failed_gates.replaceAll(';', ', ')}`);
  } else {
    cardRow(card, 'Last signal', 'none yet');
  }
  const pos = st.position;
  if (onVenue) venueRows(card, symbol, info, account, pos);
  if (simulated) cardRow(card, 'Fills', `simulated (no ${symbol} on ${account.venue.name}) · ${symbol} spread + fee ${fmtNum(account.fee_rate * 100, 2)}%/side`);
  if (pos) {
    if (!pos.venue) cardRow(card, 'Position', `${sideOf(pos).toLowerCase()} ${fmtNum(pos.qty, 4)} @ ${fmtNum(pos.entry_fill)}`);
    cardRow(card, onVenue ? `Stop / target (${symbol})` : 'Stop / target', `${fmtNum(pos.stop)}${pos.breakeven ? ' (trail)' : ''} / ${fmtNum(pos.tp)}`);
    cardRow(card, 'Unrealized', `PHP ${fmtNum(pos.unrealized_php)}`, signClass(pos.unrealized_php));
  } else {
    cardRow(card, 'Position', 'flat');
  }
  const change = start ? st.equity_php / start - 1 : 0;
  cardRow(card, 'Cash / equity', `PHP ${fmtNum(st.cash_php)} / ${fmtNum(st.equity_php)} (${change >= 0 ? '+' : ''}${(change * 100).toFixed(1)}%)`, signClass(change));
  const limit = (value, max) => (max ? `${value}/${max}` : String(value));
  cardRow(card, 'Entries today', limit(st.entries_today, account.max_entries_per_day));
  if (account.max_losses_per_day) cardRow(card, 'Losses today', limit(st.losses_today, account.max_losses_per_day));
  const lag = sig && sig.data_lag_s !== null ? `${sig.data_lag_s}s` : '–';
  cardRow(card, 'Data lag', info.lag_note ? `${lag} (${info.lag_note})` : lag);
  return card;
}

function statsRow(account, basis) {
  return manifest.stats.find((r) => acct(r) === account && r.scope === 'all' && r.basis === basis) || { n: 0 };
}

function renderComparison(box) {
  // Accounts side by side (net, plus "net with min fee" for fee-free accounts), like the report's first table.
  const columns = [];
  for (const a of manifest.accounts) {
    columns.push({ title: a.venue ? `${a.label} net (real ${a.venue.name} prices on ${a.venue.instrument})` : `${a.label} net`, row: statsRow(a.name, 'net') });
    if (a.min_fee_php === 0 && !a.fee_rate) columns.push({ title: `${a.label} with PHP ${manifest.min_fee_scenario_php}/side fee`, row: statsRow(a.name, 'net_with_min_fee') });
  }
  if (!columns.some((c) => c.row.n > 0)) return;
  const symbolDays = Object.values(manifest.symbols).reduce((sum, info) => sum + info.dates.length, 0);
  const metrics = [
    ['N', (r) => String(r.n)],
    ['trades per symbol-day', (r) => (symbolDays ? fmtNum(r.n / symbolDays) : '–')],
    ['win rate', (r) => fmtPct(r.win_rate)],
    ['exp R', (r) => fmtNum(r.expectancy_r)],
    ['95% CI R', (r) => (r.n > 1 ? `${fmtNum(r.ci95_low_r)} .. ${fmtNum(r.ci95_high_r)}` : '–')],
    ['flag', (r) => r.ci_flag || ''],
    ['total PHP', (r) => ({ text: fmtNum(r.total_php), cls: signClass(r.total_php) })],
    ['max DD PHP', (r) => fmtNum(r.max_dd_php)],
    ['profit factor', (r) => fmtNum(r.profit_factor)],
    ['% positive days', (r) => fmtPct(r.pct_positive_days)],
  ];
  box.appendChild(el('h3', 'Accounts compared (all symbols)'));
  box.appendChild(makeTable(['metric', ...columns.map((c) => c.title)],
    metrics.map(([name, cell]) => ({ cells: [name, ...columns.map((c) => cell(c.row))] }))));
}

function renderStats() {
  const box = document.getElementById('stats');
  box.replaceChildren();
  const rows = manifest.stats.filter((r) => r.n > 0 && shown(acct(r)));
  if (!rows.length) {
    box.appendChild(el('p', 'No closed trades yet.', 'muted'));
    return;
  }
  renderComparison(box);
  box.appendChild(el('h3', 'Detail'));
  const headers = ['account', 'scope', 'basis', 'N', 'win rate', 'exp R', 'exp PHP', 'total PHP', 'max DD PHP', 'profit factor', 'CI'];
  box.appendChild(makeTable(headers, rows.map((r) => ({
    cells: [accountInfo(acct(r)).label, r.scope, r.basis, String(r.n), fmtPct(r.win_rate), fmtNum(r.expectancy_r), fmtNum(r.expectancy_php),
      { text: fmtNum(r.total_php), cls: signClass(r.total_php) }, fmtNum(r.max_dd_php), fmtNum(r.profit_factor), r.ci_flag || ''],
  }))));
}

function renderTrades() {
  const box = document.getElementById('trades');
  box.replaceChildren();
  const trades = manifest.recent_trades.filter((t) => shown(acct(t)));
  if (!trades.length) {
    box.appendChild(el('p', 'No closed trades yet.', 'muted'));
    return;
  }
  const headers = ['acct', 'symbol', 'side', 'entry', 'exit', 'reason', 'R', 'net PHP', 'Coins.ph PHP'];
  const venueCell = (t) => (t.venue_src
    ? `${fmtNum(t.venue_entry_php, 1)} → ${fmtNum(t.venue_exit_php, 1)}${t.venue_src === 'live/live' ? '' : ' (model)'}`
    : '–');
  box.appendChild(makeTable(headers, trades.map((t) => ({
    data: t,
    selected: t.trade_id === selectedTradeId,
    cells: [accountInfo(acct(t)).label, t.symbol, sideOf(t), fmtDateTime(t.entry_ts), fmtTime(t.exit_ts), t.exit_reason,
      { text: fmtNum(t.r_multiple), cls: signClass(t.r_multiple) }, { text: fmtNum(t.net_pnl_php), cls: signClass(t.net_pnl_php) },
      venueCell(t)],
  })), (t) => {
    state.symbol = t.symbol;
    state.date = etDate(t.entry_ts);
    selectedTradeId = t.trade_id;
    saveState();
    syncControls();
    loadDay();
    document.getElementById('chart-wrap').scrollIntoView({ behavior: 'smooth' });
  }));
}

function renderSignals() {
  const box = document.getElementById('signals');
  box.replaceChildren();
  const rows = (bundle ? bundle.signals : []).filter((s) => shown(acct(s)));
  if (!rows.length) {
    box.appendChild(el('p', 'No notable signals on this day.', 'muted'));
    return;
  }
  const headers = ['time', 'acct', 'side', 'close', 'score', 'bias', 'action', 'regime', 'failed gates'];
  box.appendChild(makeTable(headers, rows.map((s) => ({
    cells: [fmtTime(s.decision_ts), accountInfo(acct(s)).label, sideOf(s), fmtNum(s.close), `${s.score}/10`, s.bias, s.action, s.regime_on ? 'ON' : 'OFF',
      (s.failed_gates || '').replaceAll(';', ', ')],
  }))));
}

function renderHealth() {
  const box = document.getElementById('health');
  box.replaceChildren();
  const minutes = Math.round((Date.now() / 1000 - manifest.generated_ts) / 60);
  box.appendChild(el('p', `Data generated ${fmtDateTime(manifest.generated_ts)} ${state.tz} (${minutes} min ago). ` +
    `The engine updates every ~${manifest.checkpoint_every_min} min and on each trade; GitHub's cache adds up to 5 min.`, 'muted'));
  if (!manifest.runs.length) return;
  const headers = ['started', 'ended', 'mode', 'decisions', 'entries', 'exits', 'fetch errors', 'max lag s', 'status'];
  box.appendChild(makeTable(headers, manifest.runs.map((r) => ({
    cells: [fmtDateTime(r.started_ts), r.ended_ts === null ? '–' : fmtTime(r.ended_ts), r.mode, String(r.decisions),
      String(r.buys), String(r.sells), String(r.fetch_errors), r.max_lag_s || '', r.status],
  }))));
}

function renderPanels() {
  if (!manifest) return;
  renderHeader();
  renderStatus();
  renderStats();
  renderTrades();
  renderSignals();
  renderHealth();
}

// ----- controls --------------------------------------------------------------------------------------
function datesFor(symbol) {
  const info = manifest && manifest.symbols[symbol];
  return info ? info.dates : [];
}

function fillDates() {
  const select = document.getElementById('date');
  const dates = datesFor(state.symbol);
  // Before the manifest arrives keep the saved day; afterwards fall back to the newest day.
  if (manifest && !dates.includes(state.date)) state.date = dates.length ? dates[dates.length - 1] : '';
  select.replaceChildren(...dates.slice().reverse().map((d) => {
    const option = el('option', d);
    option.value = d;
    return option;
  }));
  select.value = state.date;
}

function syncControls() {
  document.getElementById('symbol').value = state.symbol;
  fillDates();
  for (const name of ['tf', 'style', 'tz', 'account']) {
    for (const input of document.querySelectorAll(`input[name="${name}"]`)) input.checked = input.value === String(state[name]);
  }
  for (const key of Object.keys(state.show)) document.getElementById(`show-${key}`).checked = state.show[key];
}

function bindControls() {
  const changed = (redraw) => {
    saveState();
    redraw();
  };
  document.getElementById('symbol').addEventListener('change', (e) => {
    state.symbol = e.target.value;
    selectedTradeId = null;
    fillDates();
    changed(loadDay);
  });
  document.getElementById('date').addEventListener('change', (e) => {
    state.date = e.target.value;
    selectedTradeId = null;
    changed(loadDay);
  });
  for (const input of document.querySelectorAll('input[name="tf"]')) {
    input.addEventListener('change', () => { state.tf = Number(input.value); changed(render); });
  }
  for (const input of document.querySelectorAll('input[name="style"]')) {
    input.addEventListener('change', () => { state.style = input.value; changed(render); });
  }
  for (const input of document.querySelectorAll('input[name="account"]')) {
    input.addEventListener('change', () => { state.account = input.value; changed(() => { render(); renderPanels(); }); });
  }
  for (const input of document.querySelectorAll('input[name="tz"]')) {
    input.addEventListener('change', () => { state.tz = input.value; changed(() => { render(); renderPanels(); }); });
  }
  for (const key of Object.keys(state.show)) {
    document.getElementById(`show-${key}`).addEventListener('change', (e) => { state.show[key] = e.target.checked; changed(render); });
  }
  document.getElementById('theme').addEventListener('click', () => {
    state.theme = state.theme === 'dark' ? 'light' : 'dark';
    changed(() => { applyTheme(); render(); });
  });
  document.getElementById('refresh').addEventListener('click', () => refresh());
}

// ----- loading ---------------------------------------------------------------------------------------
async function loadDay() {
  const info = manifest && manifest.symbols[state.symbol];
  bars = [];
  bundle = null;
  if (!info || !state.date) {
    showNote(`No archived bars for ${state.symbol} yet.`);
    render();
    renderPanels();
    return;
  }
  try {
    const [csv, day] = await Promise.all([
      getText(`bars/1m/${info.dir}/${state.date}.csv`),
      getJSON(`dashboard/days/${info.dir}/${state.date}.json`),
    ]);
    bars = csv ? parseBars(csv) : [];
    bundle = day;
    if (!bars.length) showNote(`No bars for ${state.symbol} on ${state.date}.`);
    else if (!bundle) showNote('No overlay data for this day yet (levels, VWAP, signals); showing bars only.');
    else showNote('');
    showBanner('');
  } catch (err) {
    showBanner(err.message);
  }
  render();
  renderPanels();
}

async function refresh() {
  lastPoll = Date.now();
  try {
    const raw = await getJSON('dashboard/manifest.json');
    const next = raw && normalizeManifest(raw);
    if (!next) {
      showBanner("No dashboard data yet — it appears after the engine's next checkpoint");
      return;
    }
    showBanner('');
    const changed = !manifest || next.generated_utc !== manifest.generated_utc;
    const dates = datesFor(state.symbol);
    const onLatest = manifest && state.date === dates[dates.length - 1];
    manifest = next;
    if (changed) {
      if (onLatest) state.date = '';   // follow the newest day
      fillDates();
      await loadDay();
    } else {
      renderPanels();
    }
  } catch (err) {
    showBanner(err.message);
  }
}

function tick() {
  renderHeader();
  const due = Date.now() - lastPoll >= POLL_MS;
  if (due && document.visibilityState === 'visible' && isMarketHours()) refresh();
}

function init() {
  if (!LWC) {
    showBanner('The chart library did not load (blocked network or CDN?). Reload the page to retry.');
    return;
  }
  createChartOnce();
  syncControls();
  bindControls();
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') refresh(); });
  setInterval(tick, 60 * 1000);
  refresh();
}

init();

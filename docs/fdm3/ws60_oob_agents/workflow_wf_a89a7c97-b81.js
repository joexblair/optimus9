export const meta = {
  name: 'ws60r-to-oob-agents',
  description: "Joe 1129: 10 agents test 100 isolated ideas each on ws60r-to-oob prediction, then chat until they share a top 5",
  phases: [
    { title: 'Isolation', detail: '10 agents, 100 ideas each, in sittings of 25, no reading each other' },
    { title: 'Chat', detail: 'rounds until all 10 vote the same top 5' },
    { title: 'Result', detail: 'one scribe re-runs the shared top 5 and writes RESULT.md and chat.md' },
  ],
}

const DIR = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
const N_AGENTS = 10, IDEAS = 100, SITTING = 25, MAX_SITTINGS = 8, MAX_ROUNDS = 6
const pad = i => String(i).padStart(2, '0')

const STAT = {
  type: 'object',
  properties: {
    events: { type: 'integer' }, events_predicted: { type: 'integer' }, predictions: { type: 'integer' },
    correct: { type: 'integer' }, median_lead_min: { type: 'number', description: '-1 if no prediction' },
    days_held: { type: 'integer', description: 'days (of 7) on which the idea held' },
    base_precision: { type: 'number', description: 'the base rate: the same extremum kind without the condition, correct/predictions; -1 if not measured' },
  },
  required: ['events', 'events_predicted', 'predictions', 'correct', 'median_lead_min', 'days_held', 'base_precision'],
}
const CAND = {
  type: 'object',
  properties: {
    lines: { type: 'array', items: { type: 'string' } },
    rule: { type: 'string', description: 'the exact rule: extremum rule, when it is known, the condition, thresholds' },
    script: { type: 'string', description: 'path of the script that runs it' },
    t1min: STAT, t3min: STAT,
  },
  required: ['lines', 'rule', 'script', 't1min', 't3min'],
}
const SITTING_OUT = {
  type: 'object',
  properties: {
    ledger_count: { type: 'integer' }, yes_count: { type: 'integer' },
    top5: { type: 'array', items: CAND, maxItems: 5 },
    learned: { type: 'string', description: 'the three most useful learnings so far, with numbers' },
  },
  required: ['ledger_count', 'yes_count', 'top5', 'learned'],
}
const ROUND_OUT = {
  type: 'object',
  properties: {
    new_candidates: { type: 'array', items: CAND, description: 'refined or merged candidates you add; refer to them as NEW1, NEW2 ... in top5' },
    top5: { type: 'array', items: { type: 'string' }, minItems: 5, maxItems: 5, description: 'candidate ids, best first' },
    could_not_reproduce: { type: 'array', items: { type: 'string' }, description: 'ids whose numbers you re-ran and could not reproduce' },
    message_file: { type: 'string' },
  },
  required: ['new_candidates', 'top5', 'could_not_reproduce', 'message_file'],
}

// ---------- Isolation ----------
phase('Isolation')
const AGENTS = Array.from({ length: N_AGENTS }, (_, i) => pad(i + 1))
const iso = await parallel(AGENTS.map(nn => async () => {
  let count = 0, last = null, s = 0
  while (count < IDEAS && s < MAX_SITTINGS) {
    s += 1
    const k = Math.min(SITTING, IDEAS - count)
    const out = await agent(
`You are agent ${nn} of 10 in Joe's ws60r-to-oob research. Your folder: ${DIR}/agent${nn}/

Read ${DIR}/BRIEF.md in full first. It is Joe's brief (Part A, word for word), his answers, the data and the house rules. Follow all of it.

ISOLATION: this is your isolation time ("consider the data in isolation"). Do not open the other agents' folders or ${DIR}/chat/.

This is sitting ${s}. Your ledger holds ${count} ideas so far. First read your own agent${nn}/ledger.jsonl and agent${nn}/notes.md if they exist; they are your memory from earlier sittings.
Then run the next ${k} ideas (ledger entries ${count + 1} to ${count + k}), one at a time:
- write its yes_if;
- test it on the 1-minute and the 3-minute table;
- append its entry to ledger.jsonl;
- then the next idea.
Each idea is different from every entry already in your ledger. Let each result steer the next idea. Test one idea per entry ("test one idea. store the result as yes or no").
Keep tool output short: print summaries, never whole arrays, so you can finish all ${k} ideas in this sitting. Build and reuse your own helper module in your folder.
At the end, update notes.md with what you have learned, with numbers.

Return:
- ledger_count: the number of lines now in your ledger.jsonl;
- yes_count;
- top5: your current best 5 combos of lines (or single lines) over your WHOLE ledger, ranked by reliability and by lead distance together. Give each its exact rule, its script, and its numbers on both tables;
- learned.`,
      { label: `agent${nn} sitting ${s}`, phase: 'Isolation', schema: SITTING_OUT })
    if (!out) break
    last = out
    count = out.ledger_count
    log(`agent${nn}: ${count} ideas, ${out.yes_count} yes`)
  }
  return last ? { nn, ...last } : null
}))
const done = iso.filter(Boolean)
const short = done.filter(a => a.ledger_count < IDEAS).map(a => `agent${a.nn} ${a.ledger_count}`)
if (short.length) log(`fewer than ${IDEAS} ideas: ${short.join(', ')}`)
if (done.length < N_AGENTS) log(`agents that returned nothing: ${N_AGENTS - done.length}`)

// ---------- Chat ----------
phase('Chat')
const reg = []
let nextId = 1
const addCand = (c, by, round) => { const id = `C${nextId++}`; reg.push({ id, by: `agent${by}`, round, ...c }); return id }
for (const a of done) for (const c of a.top5) addCand(c, a.nn, 0)
log(`${reg.length} candidates from the isolation time`)

let votes = [], consensus = false, round = 0, tally = []
const chatters = done.map(a => a.nn)
while (!consensus && round < MAX_ROUNDS) {
  round += 1
  const R = pad(round)
  const prev = round === 1 ? '' :
`Read every message from the earlier rounds first: ${DIR}/chat/round*_agent*.md, oldest round first.
Last round's votes (id: votes, mean rank): ${tally.map(t => `${t.id}: ${t.n}, ${t.mean.toFixed(2)}`).join('; ')}
`
  const regText = reg.map(c => JSON.stringify(c)).join('\n')
  const outs = await parallel(chatters.map(nn => () => agent(
`You are agent ${nn} of 10 in Joe's ws60r-to-oob research. Your folder: ${DIR}/agent${nn}/
The isolation time is over. This is round ${round} of the chat ("at loop 101, the agents will bring their learnings together in a chat, and continue working until they have shared result").
Read ${DIR}/BRIEF.md again: the brief and the house rules still apply. Your own ledger and notes are in your folder. You may now read every agent's folder and the chat folder.

THE CANDIDATES (id, author, the round it was added in (0 = isolation), lines, rule, script, and numbers as its author reported them):
${regText}

${prev}This round:
1. Re-run the test yourself, on both tables, for every candidate you vote for, from its rule and its author's script. A candidate whose numbers you cannot reproduce gets no vote; list it in could_not_reproduce.
2. Keep working. Run any further test that settles a disagreement or improves a candidate. Put a refined or merged candidate in new_candidates, and refer to it in top5 as NEW1, NEW2 ... in order.
3. Write your message to ${DIR}/chat/round${R}_agent${nn}.md. Say what you checked, give the numbers in tables, and give your vote and why. Keep it short.
4. Return top5: the 5 ids you rank top, best first, by reliability and lead distance together ("statisically most reliable to predict ws60r-to-oob, and most reliable to predict from the greatest distance").
The chat ends when all agents vote the same 5 ids.`,
    { label: `agent${nn} round ${round}`, phase: 'Chat', schema: ROUND_OUT })))
  votes = []
  outs.forEach((o, j) => {
    if (!o) return
    const nn = chatters[j]
    const map = {}
    o.new_candidates.forEach((c, k) => { map[`NEW${k + 1}`] = addCand(c, nn, round) })
    const top = o.top5.map(x => map[x] || x).filter(x => reg.some(c => c.id === x))
    votes.push({ nn, top, nrp: o.could_not_reproduce })
  })
  const acc = {}
  for (const v of votes) v.top.forEach((id, r) => { (acc[id] = acc[id] || []).push(r + 1) })
  tally = Object.entries(acc).map(([id, rs]) => ({ id, n: rs.length, mean: rs.reduce((a, b) => a + b, 0) / rs.length }))
    .sort((a, b) => b.n - a.n || a.mean - b.mean)
  const key = v => [...v.top].sort().join(',')
  consensus = votes.length >= 2 && votes.every(v => v.top.length === 5 && key(v) === key(votes[0]))
  log(`round ${round}: ${votes.length} votes, ${new Set(votes.map(key)).size} different top-5 sets; leading ${tally.slice(0, 5).map(t => `${t.id} (${t.n})`).join(', ')}`)
}
if (!consensus) log(`no shared top 5 after ${MAX_ROUNDS} rounds - the scribe reports the vote as it stands`)

// ---------- Result ----------
phase('Result')
const top = tally.slice(0, 5).map(t => ({ ...t, cand: reg.find(c => c.id === t.id) }))
const SCRIBE_OUT = {
  type: 'object',
  properties: {
    result_file: { type: 'string' }, chat_file: { type: 'string' },
    top5: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string' }, lines: { type: 'array', items: { type: 'string' } }, rule: { type: 'string' },
      votes: { type: 'integer' }, mean_rank: { type: 'number' }, t1min: STAT, t3min: STAT,
      per_day_1min: { type: 'string' }, per_day_3min: { type: 'string' } },
      required: ['id', 'lines', 'rule', 'votes', 'mean_rank', 't1min', 't3min', 'per_day_1min', 'per_day_3min'] } },
    ideas: { type: 'array', items: { type: 'object', properties: { agent: { type: 'string' }, ideas: { type: 'integer' }, yes: { type: 'integer' } }, required: ['agent', 'ideas', 'yes'] } },
    open_disagreements: { type: 'string' },
  },
  required: ['result_file', 'chat_file', 'top5', 'ideas', 'open_disagreements'],
}
const result = await agent(
`You are the scribe for Joe's 10-agent ws60r-to-oob research in ${DIR}. Read BRIEF.md first.
The chat ran ${round} round(s); shared top 5 reached: ${consensus ? 'YES' : 'NO'}.
The final vote (id: votes, mean rank): ${tally.map(t => `${t.id}: ${t.n}, ${t.mean.toFixed(2)}`).join('; ')}
The top 5 by that vote, with the author's reported numbers:
${top.map(t => JSON.stringify(t.cand)).join('\n')}
Every candidate: ${reg.map(c => JSON.stringify(c)).join('\n')}
Each agent's last vote: ${votes.map(v => `agent${v.nn}: ${v.top.join(' ')}${v.nrp.length ? ' (could not reproduce ' + v.nrp.join(' ') + ')' : ''}`).join('; ')}

1. Re-run each of the top 5 yourself, from its rule and script, on both tables. Every number you report comes from your own run, printed per day as well as overall, with the base rate beside it.
2. Count each agent's ideas and yes results from agentNN/ledger.jsonl.
3. Write ${DIR}/RESULT.md: the top 5 (rule in data terms, the votes, the numbers on both tables in markdown tables), the idea counts, and any open disagreements. Use Joe's words; no evaluative adjectives.
4. Write ${DIR}/chat.md: every chat/round*_agent*.md, concatenated in round order, then agent order, each under a heading naming its agent and round.
Return the numbers from your own runs.`,
  { label: 'scribe', phase: 'Result', schema: SCRIBE_OUT })
return { consensus, rounds: round, tally, votes, candidates: reg, result }

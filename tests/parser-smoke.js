/* Smoke-test the actual parser functions embedded in index.html. Node.js only. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const scriptMatch = html.match(/<script>([\s\S]*?)<\/script>/);
assert.ok(scriptMatch, 'inline app script exists');

const script = scriptMatch[1];
const start = script.indexOf('function normalizeDigits(');
const end = script.indexOf('function updateDraftFields()', start);
assert.ok(start >= 0 && end > start, 'parser functions are present in app script');
const parserSource = script.slice(start, end);

const dateHelper = `
function dateOnly(date) {
  const d = new Date(date);
  return String(d.getFullYear()) + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
}
`;
const runParser = new Function(`${dateHelper}\n${parserSource}\nreturn { parseEntry };`)();
const { parseEntry } = runParser;

const tests = [
  {
    name: 'Hinglish credit with weekday reminder',
    phrase: 'Rafiq ko ₹500 udhaar, Friday ko yaad dilana',
    check: (entry) => {
      assert.equal(entry.type, 'credit');
      assert.equal(entry.amount, 500);
      assert.equal(entry.customer, 'Rafiq');
      assert.ok(entry.dueDate, 'weekday reminder should resolve to a date');
    },
  },
  {
    name: 'Sale with Indian comma formatting',
    phrase: 'Aaj ₹1,200 ki bikri hui',
    check: (entry) => {
      assert.equal(entry.type, 'sale');
      assert.equal(entry.amount, 1200);
      assert.equal(entry.customer, '');
    },
  },
  {
    name: 'Payment received from named customer',
    phrase: 'Meena ne ₹300 de diye',
    check: (entry) => {
      assert.equal(entry.type, 'payment');
      assert.equal(entry.amount, 300);
      assert.equal(entry.customer, 'Meena');
    },
  },
  {
    name: 'Hindi digits and credit phrase',
    phrase: 'राहुल को ₹२५० उधार, सोमवार को',
    check: (entry) => {
      assert.equal(entry.type, 'credit');
      assert.equal(entry.amount, 250);
      assert.equal(entry.customer, 'राहुल');
      assert.ok(entry.dueDate);
    },
  },
  {
    name: 'Sale with quantity and total',
    phrase: '2 chai 30 rupees',
    check: (entry) => {
      assert.equal(entry.type, 'sale');
      assert.equal(entry.amount, 30);
    },
  },
  {
    name: 'Natural English amount words and customer phrasing',
    phrase: 'Rafiq owes five hundred rupees, remind me Friday',
    check: (entry) => {
      assert.equal(entry.type, 'credit');
      assert.equal(entry.amount, 500);
      assert.equal(entry.customer, 'Rafiq');
      assert.ok(entry.dueDate);
    },
  },
  {
    name: 'Spoken Hinglish amount words',
    phrase: 'Rafiq ko paanch sau rupaye udhaar, Friday ko yaad dilana',
    check: (entry) => {
      assert.equal(entry.type, 'credit');
      assert.equal(entry.amount, 500);
      assert.equal(entry.customer, 'Rafiq');
      assert.ok(entry.dueDate);
    },
  },
  {
    name: 'Dedicated Roman-script Hinglish sample with a weekday reminder',
    phrase: 'Rahul ko paanch sau rupaye udhaar diya, Friday ko yaad dilana',
    check: (entry) => {
      assert.equal(entry.type, 'credit');
      assert.equal(entry.amount, 500);
      assert.equal(entry.customer, 'Rahul');
      assert.ok(entry.dueDate);
    },
  },
  {
    name: 'Spoken Hindi amount words',
    phrase: 'राहुल को पाँच सौ रुपये उधार, शुक्रवार को याद दिलाना',
    check: (entry) => {
      assert.equal(entry.type, 'credit');
      assert.equal(entry.amount, 500);
      assert.equal(entry.customer, 'राहुल');
      assert.ok(entry.dueDate);
    },
  },
  {
    name: 'Marathi credit with attached customer suffix and Friday reminder',
    phrase: 'राहुलला पाचशे रुपये उधारी दिली, शुक्रवारी आठवण करून द्या',
    check: (entry) => {
      assert.equal(entry.type, 'credit');
      assert.equal(entry.amount, 500);
      assert.equal(entry.customer, 'राहुल');
      assert.ok(entry.dueDate);
    },
  },
  {
    name: 'Marathi payment with attached customer suffix and number words',
    phrase: 'मीनाकडून तीनशे रुपये मिळाले',
    check: (entry) => {
      assert.equal(entry.type, 'payment');
      assert.equal(entry.amount, 300);
      assert.equal(entry.customer, 'मीना');
    },
  },
  {
    name: 'Marathi sale with Devanagari digits',
    phrase: 'आज १२० रुपये विक्री झाली',
    check: (entry) => {
      assert.equal(entry.type, 'sale');
      assert.equal(entry.amount, 120);
      assert.equal(entry.customer, '');
    },
  },
  {
    name: 'Credit intent is not mistaken for payment when user says gave',
    phrase: 'I gave Rafiq five hundred rupees on credit, Friday reminder',
    check: (entry) => {
      assert.equal(entry.type, 'credit');
      assert.equal(entry.amount, 500);
      assert.equal(entry.customer, 'Rafiq');
      assert.ok(entry.dueDate);
    },
  },
  {
    name: 'Non-transaction spoken words are not mistaken for an amount',
    phrase: 'One two three',
    check: (entry) => {
      assert.equal(entry.amount, 0);
    },
  },
];

for (const test of tests) {
  const result = parseEntry(test.phrase);
  test.check(result);
  console.log(`PASS: ${test.name}`);
}

console.log(`\n${tests.length} parser smoke tests passed.`);

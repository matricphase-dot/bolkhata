/* Integration smoke-test the entry, review, save, question, and voice paths with simulated browser speech APIs. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { JSDOM } = require('jsdom');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const speech = {
  voices: [
    { name: 'English test voice', lang: 'en-IN' },
    { name: 'Hindi test voice', lang: 'hi-IN' },
    { name: 'Marathi test voice', lang: 'mr-IN' },
  ],
  spoken: [],
  listeners: {},
  getVoices() { return this.voices; },
  addEventListener(name, callback) { this.listeners[name] = callback; },
  dispatch(name) { if (this.listeners[name]) this.listeners[name](); },
  cancel() {},
  speak(utterance) { this.spoken.push(utterance); },
};

const dom = new JSDOM(html, {
  url: 'https://bolkhata.test/',
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  beforeParse(window) {
    const NativeDate = window.Date;
    let clock = new NativeDate('2026-11-30T23:59:00');
    class FakeDate extends NativeDate {
      constructor(...args) { super(...(args.length ? args : [clock.getTime()])); }
      static now() { return clock.getTime(); }
      static parse(...args) { return NativeDate.parse(...args); }
      static UTC(...args) { return NativeDate.UTC(...args); }
    }
    window.Date = FakeDate;
    window.__setClock = (value) => { clock = new NativeDate(value); };
    window.HTMLElement.prototype.scrollIntoView = function scrollIntoView() {};
    window.confirm = () => true;
    window.SpeechSynthesisUtterance = class SpeechSynthesisUtterance {
      constructor(text) { this.text = text; this.lang = ''; this.rate = 1; this.voice = null; }
    };
    Object.defineProperty(window, 'speechSynthesis', { value: speech, configurable: true });
    window.__nextTranscript = '';
    window.webkitSpeechRecognition = class FakeSpeechRecognition {
      constructor() { this.lang = ''; window.__lastRecognition = this; }
      start() {
        this.onstart?.();
        const item = [];
        item[0] = { transcript: window.__nextTranscript };
        this.onresult?.({ results: [item] });
        this.onend?.();
      }
      stop() { this.onend?.(); }
    };
  },
});

const { window } = dom;
const $ = (id) => window.document.getElementById(id);
const storageKey = 'bolkhata-demo-v1';

try {
  assert.ok($('activityList').children.length > 0, 'fictional ledger renders at startup');
  const expectedTodayLabel = () => new window.Intl.DateTimeFormat('en-IN', {
    weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'
  }).format(new window.Date()).toUpperCase();
  const labelBeforeMidnight = $('todayLabel').textContent;
  assert.equal(labelBeforeMidnight, expectedTodayLabel(), 'today label uses the current device date on load');
  assert.equal(window.getComputedStyle(window.document.querySelector('.brand-copy')).flexDirection, 'column', 'brand title and tagline stack vertically');
  assert.equal(window.getComputedStyle(window.document.querySelector('.brand-name')).display, 'block');
  assert.equal(window.getComputedStyle(window.document.querySelector('.brand-tag')).display, 'block');

  window.__setClock('2026-12-01T00:00:05');
  window.dispatchEvent(new window.Event('focus'));
  assert.notEqual($('todayLabel').textContent, labelBeforeMidnight, 'date refreshes when returning to the tab after midnight');
  assert.equal($('todayLabel').textContent, expectedTodayLabel());
  assert.equal($('salesMetric').textContent, '₹0', 'daily summary recalculates after the date rolls over');

  const beforeDraft = window.localStorage.getItem(storageKey);
  assert.equal($('voiceLanguage').querySelectorAll('option').length, 4, 'English, Hindi, Hinglish, and Marathi modes are available');
  $('voiceLanguage').value = 'en-IN';
  $('voiceLanguage').dispatchEvent(new window.Event('change', { bubbles: true }));
  assert.equal(window.document.querySelectorAll('.example-chip')[0].dataset.phrase, 'Rafiq owes ₹250, remind me Friday', 'English mode uses an English sample');

  $('voiceLanguage').value = 'hi-Latn-IN';
  $('voiceLanguage').dispatchEvent(new window.Event('change', { bubbles: true }));
  const hinglishPhrase = 'Rahul ko paanch sau rupaye udhaar diya, Friday ko yaad dilana';
  assert.equal(window.document.querySelectorAll('.example-chip')[0].dataset.phrase, hinglishPhrase, 'Hinglish mode uses a Roman-script sample');
  assert.equal(window.document.querySelectorAll('.question-chip')[0].dataset.query, 'Kis ka udhaar baaki hai?', 'Hinglish mode localizes the sample question');
  window.__nextTranscript = hinglishPhrase;
  $('micButton').click();
  assert.equal(window.__lastRecognition.lang, 'hi-IN', 'Hinglish microphone capture requests the Hindi recognition engine');
  assert.equal($('entryInput').value, hinglishPhrase);
  assert.equal(window.localStorage.getItem(storageKey), beforeDraft, 'Hinglish capture does not save a draft');
  $('reviewButton').click();
  assert.equal($('draftType').value, 'credit');
  assert.equal(Number($('draftAmount').value), 500);
  assert.equal($('draftCustomer').value, 'Rahul');
  assert.ok($('draftDue').value, 'Hinglish weekday reminder is parsed');
  assert.equal(speech.spoken.at(-1).lang, 'hi-IN', 'Hinglish read-back uses an installed Hindi voice');
  assert.ok(speech.spoken.at(-1).text.includes('Rahul ko ₹500 udhaar diya'), 'Hinglish review is read back in Roman script');
  assert.equal(window.localStorage.getItem(storageKey), beforeDraft, 'Hinglish review is not a save');
  $('cancelDraftButton').click();
  $('questionInput').value = 'Kis ka udhaar baaki hai?';
  $('askForm').dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
  assert.ok($('answerText').textContent.includes('Udhaar baaki hai:'), 'Hinglish question receives a Roman-script answer');
  assert.ok($('answerText').textContent.includes('Rafiq'), 'Hinglish answer uses the saved demo ledger');
  assert.equal(speech.spoken.at(-1).lang, 'hi-IN', 'Hinglish answer uses an installed Hindi voice');

  $('voiceLanguage').value = 'mr-IN';
  $('voiceLanguage').dispatchEvent(new window.Event('change', { bubbles: true }));
  assert.equal(window.document.querySelectorAll('.example-chip')[0].dataset.phrase, 'राहुलला पाचशे रुपये उधारी दिली, शुक्रवारी आठवण करून द्या');
  assert.equal(window.document.querySelectorAll('.question-chip')[0].dataset.query, 'कोणाची उधारी बाकी आहे?');
  assert.equal($('speechVoiceStatus').hidden, true, 'native Marathi voice is selected when available');

  window.__nextTranscript = 'राहुलला पाचशे रुपये उधारी दिली, शुक्रवारी आठवण करून द्या';
  $('micButton').click();
  assert.equal(window.__lastRecognition.lang, 'mr-IN', 'microphone recognition requests Marathi');
  assert.equal($('entryInput').value, window.__nextTranscript, 'recognized sample reaches the editable input');
  assert.equal(window.localStorage.getItem(storageKey), beforeDraft, 'capturing a phrase never saves it');

  $('reviewButton').click();
  assert.equal($('draftPanel').hidden, false, 'review panel opens');
  assert.equal($('draftType').value, 'credit');
  assert.equal(Number($('draftAmount').value), 500);
  assert.equal($('draftCustomer').value, 'राहुल');
  assert.ok($('draftDue').value, 'Marathi weekday reminder is parsed');
  assert.equal(window.localStorage.getItem(storageKey), beforeDraft, 'review is not a save');
  assert.equal(speech.spoken.at(-1).lang, 'mr-IN', 'read-back uses Marathi voice when available');
  assert.equal(speech.spoken.at(-1).voice.name, 'Marathi test voice');
  assert.ok(speech.spoken.at(-1).text.includes('₹५००'), 'Marathi read-back localizes currency digits');
  assert.ok(speech.spoken.at(-1).text.includes('शुक्रवार'), 'Marathi read-back localizes reminder date');

  $('draftAmount').value = '550';
  $('saveButton').click();
  const saved = JSON.parse(window.localStorage.getItem(storageKey));
  const added = saved.at(-1);
  assert.equal(added.type, 'credit');
  assert.equal(added.amount, 550, 'editable draft values are saved after explicit confirmation');
  assert.equal(added.customer, 'राहुल');
  assert.equal($('draftPanel').hidden, true);
  assert.ok($('outstandingMetric').textContent.includes('1,650'), 'summary updates after confirmation');

  window.__nextTranscript = 'कोणाची उधारी बाकी आहे?';
  $('askMicButton').click();
  assert.equal(window.__lastRecognition.lang, 'mr-IN', 'question microphone also requests Marathi');
  assert.ok($('answerText').textContent.includes('उधारी बाकी आहे'), 'saved ledger is answered in Marathi');
  assert.ok($('answerText').textContent.includes('राहुल'), 'answer includes the saved customer');
  assert.equal(speech.spoken.at(-1).lang, 'mr-IN', 'Marathi answer uses available Marathi voice');

  speech.voices = speech.voices.filter((voice) => voice.lang !== 'mr-IN');
  speech.dispatch('voiceschanged');
  assert.equal($('speechVoiceStatus').hidden, false, 'missing Marathi voice is disclosed');
  assert.ok($('speechVoiceStatus').textContent.includes('Hindi voice'), 'Hindi voice fallback is explained');
  $('questionInput').value = 'कोणाची उधारी बाकी आहे?';
  $('askForm').dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
  assert.equal(speech.spoken.at(-1).lang, 'hi-IN', 'available Hindi voice is used as an explicit fallback');
  assert.equal(speech.spoken.at(-1).voice.name, 'Hindi test voice');
  assert.ok($('answerText').textContent.includes('राहुल'), 'fallback does not hide the Marathi text answer');

  const countBeforeMute = speech.spoken.length;
  $('voiceReplyToggle').click();
  assert.equal($('voiceReplyToggle').getAttribute('aria-pressed'), 'false');
  $('questionInput').value = 'आजची विक्री किती झाली?';
  $('askForm').dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
  assert.equal(speech.spoken.length, countBeforeMute, 'voice replies can be turned off');
  assert.ok($('answerText').textContent.includes('आजची नोंदवलेली विक्री'), 'text answer remains available while muted');

  const beforeInvalid = window.localStorage.getItem(storageKey);
  $('entryInput').value = 'One two three';
  $('reviewButton').click();
  assert.equal($('draftPanel').hidden, true, 'an amount-free phrase cannot be reviewed as a transaction');
  assert.equal(window.localStorage.getItem(storageKey), beforeInvalid, 'invalid phrase is not saved');

  console.log('PASS: date rollover refreshes the label and daily summary; brand title/tagline stack cleanly');
  console.log('PASS: four language modes, English sample, and Hinglish capture/review/read-back/Q&A');
  console.log('PASS: Marathi sample and language-specific prompts');
  console.log('PASS: simulated microphone capture -> read-back -> editable review -> explicit save');
  console.log('PASS: Marathi ledger question -> answer and spoken reply');
  console.log('PASS: visible Hindi speech fallback, mute control, and invalid-entry guard');
} finally {
  window.close();
}

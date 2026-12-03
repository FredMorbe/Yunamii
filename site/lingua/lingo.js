// The product page of Yunamii Lingua. Menu, header state and scroll reveal are the main page's (../js/ui.js);
// the word card of the hero and the row of screens are its own.
import { initUI } from '../js/ui.js';

const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;

// Words as the app's courses write them: [what is written, the reading under it, what a voice should say]
const WORDS = {
  cat: { en: 'cat', alt: 'A cat made of coloured paper', zh: ['貓', 'māo · ㄇㄠ', '貓'], ja: ['猫', 'neko · ねこ', 'ねこ'], ko: ['고양이', 'goyangi', '고양이'] },
  bird: { en: 'bird', alt: 'A blue budgie made of coloured paper', zh: ['鳥', 'niǎo · ㄋㄧㄠˇ', '鳥'], ja: ['鳥', 'tori · とり', 'とり'], ko: ['새', 'sae', '새'] },
  fish: { en: 'fish', alt: 'A goldfish made of coloured paper', zh: ['魚', 'yú · ㄩˊ', '魚'], ja: ['魚', 'sakana · さかな', 'さかな'], ko: ['물고기', 'mulgogi', '물고기'] },
  tea: { en: 'tea', alt: 'A cup of tea made of coloured paper', zh: ['茶', 'chá · ㄔㄚˊ', '茶'], ja: ['お茶', 'ocha · おちゃ', 'おちゃ'], ko: ['차', 'cha', '차'] },
  flower: { en: 'flower', alt: 'A flower made of coloured paper', zh: ['花', 'huā · ㄏㄨㄚ', '花'], ja: ['花', 'hana · はな', 'はな'], ko: ['꽃', 'kkot', '꽃'] },
};

// voices: the language tags a voice may carry, the best first (zh-HK would be Cantonese, so it is not one of them)
const LANGS = {
  zh: { name: 'Chinese', tag: 'zh-Hant', speak: 'zh-TW', voices: ['zh-tw', 'zh-cn'] },
  ja: { name: 'Japanese', tag: 'ja', speak: 'ja-JP', voices: ['ja'] },
  ko: { name: 'Korean', tag: 'ko', speak: 'ko-KR', voices: ['ko'] },
};

function initWordCard() {
  const $ = (id) => {
    const el = document.getElementById(id);
    if (!el) throw new Error(`lingo: #${id} not found`);
    return el;
  };
  const card = $('card'), pic = $('cardPic'), reading = $('cardReading'), written = $('cardWord'), meaning = $('cardMeaning');
  const hear = $('hear'), note = $('voiceNote');
  const langButtons = [...document.querySelectorAll('[data-lang]')];
  const wordButtons = [...document.querySelectorAll('[data-word]')];
  const peeks = [...document.querySelectorAll('[data-peek]')];
  const synth = window.speechSynthesis;
  const state = { word: 'cat', lang: 'zh' };

  const say = (text) => { note.textContent = text; note.hidden = !text; };

  const voiceFor = (lang) => {
    const voices = synth.getVoices();
    for (const wanted of LANGS[lang].voices) {
      const voice = voices.find((v) => v.lang.toLowerCase().replace('_', '-').startsWith(wanted));
      if (voice) return voice;
    }
    return null;
  };

  // The voice is the device's own, as in the app. A device that lists its voices and has none for the language says so.
  const updateVoice = () => {
    if (!synth) { hear.hidden = true; say('This browser cannot read words aloud.'); return; }
    const missing = synth.getVoices().length > 0 && !voiceFor(state.lang);
    hear.disabled = missing;
    say(missing ? `This device has no ${LANGS[state.lang].name} voice.` : '');
  };

  const render = () => {
    const word = WORDS[state.word];
    const [text, sound] = word[state.lang];
    card.lang = LANGS[state.lang].tag;
    pic.src = `assets/words/${state.word}.webp`;
    pic.alt = word.alt;
    reading.textContent = sound;
    written.textContent = text;
    meaning.textContent = word.en;
    langButtons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === state.lang)));
    wordButtons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.word === state.word)));
    Object.keys(LANGS).filter((l) => l !== state.lang).forEach((lang, i) => {
      const peek = peeks[i];
      const label = peek.querySelector('.peek-word');
      peek.dataset.peek = lang;
      label.textContent = word[lang][0];
      label.lang = LANGS[lang].tag;
      peek.querySelector('small').textContent = LANGS[lang].name;
      peek.setAttribute('aria-label', `Show the card in ${LANGS[lang].name}`);
    });
    updateVoice();
  };

  const change = (patch) => {
    synth?.cancel();
    Object.assign(state, patch);
    render();
    if (reduceMotion) return;
    card.classList.remove('is-turning');
    void card.offsetWidth; // restart the keyframes
    card.classList.add('is-turning');
  };

  langButtons.forEach((b) => b.addEventListener('click', () => change({ lang: b.dataset.lang })));
  wordButtons.forEach((b) => b.addEventListener('click', () => change({ word: b.dataset.word })));
  peeks.forEach((b) => b.addEventListener('click', () => change({ lang: b.dataset.peek })));

  hear.addEventListener('click', () => {
    const utterance = new SpeechSynthesisUtterance(WORDS[state.word][state.lang][2]);
    utterance.lang = LANGS[state.lang].speak;
    const voice = voiceFor(state.lang);
    if (voice) utterance.voice = voice;
    utterance.rate = 0.85;
    utterance.onerror = (e) => {
      if (e.error !== 'canceled' && e.error !== 'interrupted') say(`The voice could not play (${e.error}).`);
    };
    say('');
    synth.cancel();
    synth.speak(utterance);
  });
  synth?.addEventListener('voiceschanged', updateVoice);

  render();
}

// rows of screens scroll sideways by themselves (touch, trackpad, keyboard); the arrows step one screen
function initRails() {
  document.querySelectorAll('[data-rail]').forEach((rail) => {
    const track = rail.querySelector('.rail-track');
    const prev = rail.querySelector('[data-rail-prev]');
    const next = rail.querySelector('[data-rail-next]');
    const step = (dir) => {
      const [a, b] = track.children;
      track.scrollBy({ left: dir * (b.offsetLeft - a.offsetLeft), behavior: reduceMotion ? 'auto' : 'smooth' });
    };
    const update = () => {
      prev.disabled = track.scrollLeft < 4;
      next.disabled = track.scrollLeft > track.scrollWidth - track.clientWidth - 4;
    };
    prev.addEventListener('click', () => step(-1));
    next.addEventListener('click', () => step(1));
    track.addEventListener('scroll', update, { passive: true });
    addEventListener('resize', update);
    update();
  });
}

initUI({ reduceMotion });
initWordCard();
initRails();

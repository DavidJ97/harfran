// stdin: JSON array of strings -> stdout: JSON array of {num:[...], mark:[...]} (pinyin-pro, MIT)
const { pinyin } = require('pinyin-pro');
let s = '';
process.stdin.on('data', d => s += d).on('end', () => {
  const out = JSON.parse(s).map(t => ({
    num: pinyin(t, { type: 'array', toneType: 'num', v: true }),
    mark: pinyin(t, { type: 'array' })
  }));
  process.stdout.write(JSON.stringify(out));
});

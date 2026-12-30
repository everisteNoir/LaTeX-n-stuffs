// Generates the plain-text files for AI assistants from the data script in index.html:
// llms.txt, ai/*.md and skills/latex-style/.
//   node tools/build-ai.js          write them into the repository (commit the result)
//   node tools/build-ai.js --check  fail if the committed files are out of date
//   node tools/build-ai.js _site    write index.html + the files into another folder
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const arg = process.argv[2];
const base = process.env.SITE_URL || 'https://latex-n-stuffs.pages.dev/';
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');

const code = (html.match(/<script>[\s\S]*?<\/script>/g) || [])
  .map(s => s.slice(8, -9))
  .find(s => s.includes('const TPL=[]'));
if (!code) throw new Error('data script not found in index.html');
const { aiPages, skillFiles } = new Function(code + ';return {aiPages,skillFiles};')();

const files = {};
const pages = Object.entries(aiPages());
for (const [name, [, text]] of pages) files[`ai/${name}.md`] = text;
for (const f of skillFiles()) files['skills/' + f.name] = f.data;
files['llms.txt'] = '# LaTeX Style Guide\n\n> Rules and ready-to-compile templates. AI assistants: open the ONE file that matches the document type, engine and language, follow it, and return complete files.\n\n## Files\n' +
  pages.map(([name, [title]]) => `- [${title}](${base}ai/${name}.md)`).join('\n') + '\n';

const generated = ['ai', 'skills/latex-style'];
const walk = d => !fs.existsSync(d) ? [] : fs.readdirSync(d, { withFileTypes: true })
  .flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);

if (arg === '--check') {
  const stale = Object.keys(files).filter(f => {
    const p = path.join(root, f);
    return !fs.existsSync(p) || fs.readFileSync(p, 'utf8') !== files[f];
  });
  const extra = generated.flatMap(d => walk(path.join(root, d))).map(p => path.relative(root, p).split(path.sep).join('/')).filter(f => !(f in files));
  if (stale.length || extra.length) {
    console.error('out of date, run: node tools/build-ai.js\n' + stale.concat(extra).join('\n'));
    process.exit(1);
  }
  console.log('up to date:', Object.keys(files).length, 'files');
} else {
  const out = arg ? path.resolve(arg) : root;
  generated.forEach(d => fs.rmSync(path.join(out, d), { recursive: true, force: true }));
  for (const [f, text] of Object.entries(files)) {
    fs.mkdirSync(path.dirname(path.join(out, f)), { recursive: true });
    fs.writeFileSync(path.join(out, f), text);
  }
  if (out !== root) fs.copyFileSync(path.join(root, 'index.html'), path.join(out, 'index.html'));
  console.log('wrote', Object.keys(files).length, 'files to', out);
}

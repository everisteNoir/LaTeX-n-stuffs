// Builds the published site: index.html + plain-text files for AI assistants (llms.txt, ai/*.md).
// Usage: node tools/build-ai.js [outDir]   (default _site). Single source: the data script in index.html.
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const out = path.resolve(process.argv[2] || path.join(root, '_site'));
const base = process.env.SITE_URL || 'https://everistenoir.github.io/LaTeX-n-stuffs/';
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');

const code = (html.match(/<script>[\s\S]*?<\/script>/g) || [])
  .map(s => s.slice(8, -9))
  .find(s => s.includes('const TPL=[]'));
if (!code) throw new Error('data script not found in index.html');
const d = new Function(code + ';return {TPL,CONV,templateMd,guide,guideCommon,guideArticle,guideBook,guideBeamer,guideMacros};')();

const tpl = t => d.TPL.filter(x => x.t === t).map(d.templateMd).join('');
const homeworkRules = d.CONV.split('\n').filter(l => /Homework/.test(l)).join('\n');
const exam = d.TPL.find(x => x.t === 'exam');
const plain = s => s.replace(/<[^>]*>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');

const pages = {
  common: ['Rules for any LaTeX document', d.guideCommon()],
  article: ['Article: rules and templates', d.guideArticle() + tpl('art')],
  book: ['Book/Report: rules and templates', d.guideBook() + tpl('book')],
  homework: ['Homework: rules and templates', d.guideCommon() + '\n## Homework\n' + homeworkRules + '\n' + tpl('hw')],
  beamer: ['Beamer and Slidev: rules and templates', d.guideCommon() + '\n' + d.guideBeamer() + '\n' + tpl('bm')],
  exam: ['Vietnamese exam: instructions and template', '# Exam\n' + exam.guide.map(g => '- ' + plain(g)).join('\n') + '\n' + tpl('exam')],
  full: ['Every rule, convention and the checklist', d.guide()],
  macros: ['Macro definitions', d.guideMacros()]
};

fs.mkdirSync(path.join(out, 'ai'), { recursive: true });
fs.copyFileSync(path.join(root, 'index.html'), path.join(out, 'index.html'));
for (const [name, [, text]] of Object.entries(pages)) fs.writeFileSync(path.join(out, 'ai', name + '.md'), text);
fs.writeFileSync(path.join(out, 'llms.txt'),
  '# LaTeX Style Guide\n\n> Rules and ready-to-compile templates. AI assistants: open the ONE file that matches the document type, follow every rule in it, and copy its template verbatim.\n\n## Files\n' +
  Object.entries(pages).map(([name, [title]]) => `- [${title}](${base}ai/${name}.md)`).join('\n') + '\n');
console.log('built', Object.keys(pages).length, 'files +', 'llms.txt in', out);

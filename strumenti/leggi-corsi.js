// Lettura dei soli JS dei corsi del repository fidato, non di file esterni.
// Il contesto VM evita dipendenze dal DOM; non e' una sandbox di sicurezza.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const dir = path.join(root, 'js', 'corsi');
const config = fs.readFileSync(path.join(root, 'js/config-media.js'), 'utf8');
const files = fs.readdirSync(dir).filter(x => x.endsWith('.js')).sort();
const result = files.map(file => {
  const ctx = vm.createContext({});
  vm.runInContext(config, ctx, {timeout: 1000});
  vm.runInContext(fs.readFileSync(path.join(dir, file), 'utf8'), ctx, {timeout: 1000, filename:file});
  const data = vm.runInContext(`({
    nome: typeof NomeCorso === 'undefined' ? '' : NomeCorso,
    archivio: ArchivioCorso, prefisso: PrefissoFile,
    cifre: typeof CifreNumeroLezione === 'undefined' ? 3 : CifreNumeroLezione,
    video: typeof MostraVideoLezioni === 'undefined' ? true : MostraVideoLezioni,
    lezioni: Array.from(Lezioni).map((d,i)=> d && i>0 ? {indice:i,dati:d} : null).filter(Boolean),
    documenti: typeof DocumentiCorso === 'undefined' ? [] : DocumentiCorso,
    base: MEDIA.archivioDidattico
  })`, ctx, {timeout:1000});
  if (!data.lezioni.length || !data.archivio || !data.prefisso || !Number.isInteger(data.cifre) || data.cifre < 1)
    throw Error(`Dati incompleti: ${file}`);
  return {file,...data};
});
if (!result.length) throw Error('Nessun corso trovato');
console.log(JSON.stringify(result));

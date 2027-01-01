import { copyFileSync, lstatSync, mkdirSync, readFileSync, readdirSync } from 'node:fs'
import { dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

process.chdir(fileURLToPath(new URL('.', import.meta.url)))
const files = readFileSync('public-files.txt', 'utf8').trim().split(/\r?\n/)
const allowed = /^(?:gallery\.js|style\.css|index\.html|[a-z0-9-]+\/(?:index\.html|(?:preview|renders)\/[a-zA-Z0-9-]+\.(?:png|jpg)))$/
for (const file of files) {
  if (!allowed.test(file)) throw Error('Nepovolená cesta: ' + file)
  for (let path = file; path !== '.'; path = dirname(path)) {
    const stat = lstatSync(path)
    if (path === file ? !stat.isFile() : !stat.isDirectory()) {
      throw Error('Neplatný súbor alebo odkaz: ' + path)
    }
  }
}

// Never publish stale files from an earlier build.
const output = 'dist'
mkdirSync(output, { recursive: true })
if (!lstatSync(output).isDirectory() || readdirSync(output).length) {
  throw Error('Build vyžaduje prázdny priečinok dist.')
}
for (const file of files) {
  mkdirSync(dirname(output + '/' + file), { recursive: true })
  copyFileSync(file, output + '/' + file)
}
console.log('Verejné súbory: ' + files.length)

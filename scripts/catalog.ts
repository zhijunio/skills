import { createHash, randomUUID } from "node:crypto"
import {
  cpSync,
  existsSync,
  lstatSync,
  mkdirSync,
  readFileSync,
  readdirSync,
  realpathSync,
  renameSync,
  writeFileSync,
} from "node:fs"
import { homedir } from "node:os"
import { join, resolve, basename } from "node:path"

export const root = resolve(import.meta.dir, "..")
export const home = homedir()
export const globalRoot = join(home, ".agents/skills")
export const lib = join(root, ".library")
export const registry = join(lib, "registry.json")
export const read = (p: string) => readFileSync(p, "utf8")
export const yaml = (p: string) => Bun.YAML.parse(read(p)) as any
export const config = yaml(join(root, "scenarios.yaml"))
export const scenarios = config.scenarios
export const stat = (path: string) => lstatSync(path, { throwIfNoEntry: false })
export function requireSafe(ok: unknown, message: string): asserts ok {
  if (!ok) throw new Error(message)
}
export function nameOf(name: string) {
  requireSafe(/^[a-z0-9][a-z0-9._-]*$/.test(name), "Invalid skill name")
  return name
}
export function directory(path: string) {
  if (!stat(path)) mkdirSync(path, { recursive: true, mode: 0o700 })
  requireSafe(stat(path)?.isDirectory(), "Expected a real directory: " + path)
  return path
}
export function save(path: string, obj: unknown) {
  const temp = path + "." + randomUUID()
  writeFileSync(temp, JSON.stringify(obj, null, 2) + "\n", { mode: 0o600, flag: "wx" })
  renameSync(temp, path)
}
export function backup(label: string) {
  return directory(join(directory(join(directory(lib), "history")), nameOf(label) + "-" + randomUUID()))
}
export function inspect(dir: string, strict = false) {
  const match = read(join(dir, "SKILL.md")).match(/^---\r?\n([\s\S]*?)\r?\n---\s*$/m)
  requireSafe(match, "Missing frontmatter: " + dir)
  const meta = Bun.YAML.parse(match[1]) as any
  requireSafe(typeof meta.description === "string" && meta.description.trim(), "Missing description: " + dir)
  if (strict) {
    requireSafe(Object.keys(meta).length === 2 && meta.description.length <= 1024, "Invalid frontmatter: " + dir)
    requireSafe(/^[a-z0-9-]+$/.test(meta.name), "Invalid public skill name: " + dir)
  }
  return nameOf(meta.name)
}
function object(kind: string, buf: Buffer) {
  return createHash("sha1")
    .update(kind + " " + buf.length + "\0")
    .update(buf)
    .digest()
}
export function tree(dir: string): string {
  requireSafe(stat(dir)?.isDirectory(), "Invalid source directory: " + dir)
  const children = readdirSync(dir, { withFileTypes: true }).filter((d) => d.name !== ".DS_Store")
  const key = (d: (typeof children)[number]) => Buffer.from(d.name + (d.isDirectory() ? "/" : ""))
  children.sort((a, b) => Buffer.compare(key(a), key(b)))
  const parts = children.flatMap((d) => {
    const path = join(dir, d.name)
    requireSafe(
      (d.isFile() || d.isDirectory()) &&
        !/^(?:\.git|\.env(?:\..*)?|credentials\.json|.*\.(?:pem|key))$/i.test(d.name),
      "Unsupported local file: " + path,
    )
    const mode = d.isDirectory() ? "40000" : lstatSync(path).mode & 0o111 ? "100755" : "100644"
    const digest = d.isDirectory() ? Buffer.from(tree(path), "hex") : object("blob", readFileSync(path))
    return [Buffer.from(mode + " " + d.name + "\0"), digest]
  })
  return object("tree", Buffer.concat(parts)).toString("hex")
}
export type Entry = {
  type: "managed" | "fork" | "upstream"
  source?: string
  folder?: string
  version?: string
  installed?: string
  baseline?: string
}
export type Entries = Record<string, Entry>
export function entries(): Entries {
  return existsSync(registry) ? JSON.parse(read(registry)) : {}
}
export function imported(n: string) {
  return join(lib, "skills", nameOf(n))
}
export function publicSkills() {
  const result = new Map<string, string>()
  for (const folder of config.catalogs) {
    for (const cat of readdirSync(join(root, folder), { withFileTypes: true }).filter((d) =>
      d.isDirectory(),
    )) {
      const parent = join(root, folder, cat.name)
      for (const d of readdirSync(parent, { withFileTypes: true }).filter((d) => d.isDirectory())) {
        const n = nameOf(d.name)
        requireSafe(!result.has(n), "Duplicate catalog skill: " + n)
        result.set(n, join(parent, n))
      }
    }
  }
  return result
}
export function inventory(catalog = publicSkills()) {
  const result = new Map(catalog)
  for (const [n, dir] of Object.entries(config.local as Record<string, string>)) {
    requireSafe(!result.has(n), "Duplicate local skill: " + n)
    const path = resolve(root, dir.replace(/^~\//, home + "/"))
    if (existsSync(join(path, "SKILL.md"))) result.set(nameOf(n), path)
  }
  for (const [n, e] of Object.entries(entries())) {
    const path = e.type === "managed" ? join(globalRoot, nameOf(n)) : imported(n)
    result.set(result.has(n) ? "external:" + n : n, path)
  }
  return result
}
export function importInstalled(apply: boolean) {
  const all = entries()
  const catalog = new Set(inventory().values())
  const lock = join(home, ".agents/.skill-lock.json")
  const sources = existsSync(lock) ? JSON.parse(read(lock)).skills : {}
  const pending = []
  for (const n of readdirSync(globalRoot).sort()) {
    if (n.startsWith(".") || Object.hasOwn(all, n)) continue
    const from = join(globalRoot, n)
    if (!existsSync(join(from, "SKILL.md"))) continue
    if (stat(from)?.isSymbolicLink() && catalog.has(realpathSync(from))) continue
    requireSafe(inspect(from) === n, "Folder/name mismatch: " + n)
    const src = sources[n]
    if (!src || stat(from)?.isSymbolicLink()) {
      all[n] = { type: "managed" }
      continue
    }
    const installed = tree(from)
    const path = src.skillPath as string | undefined
    const git =
      src.sourceType === "github" &&
      typeof path === "string" &&
      /^(?:[\w.-]+\/)*SKILL\.md$/.test(path) &&
      !path.split("/").includes("..") &&
      /^[\w.-]+\/[\w.-]+$/.test(src.source) &&
      /^[a-f0-9]{40}$/.test(src.commit)
    const type = git && src.skillFolderHash === installed ? "upstream" : "fork"
    all[n] = {
      type,
      installed,
      baseline: installed,
      ...(git
        ? { source: src.source, folder: path!.slice(0, -8).replace(/\/$/, ""), version: src.commit }
        : {}),
    }
    const target = imported(n)
    requireSafe(!stat(target) || tree(target) === installed, "Local import conflict: " + n)
    if (!stat(target)) pending.push({ from, target, installed })
  }
  if (apply) {
    directory(join(directory(lib), "skills"))
    for (const { from, target, installed } of pending) {
      cpSync(from, target, { recursive: true, force: false, errorOnExist: true })
      requireSafe(tree(target) === installed, "Import mismatch: " + basename(target))
    }
    save(registry, all)
  }
  console.log(
    JSON.stringify({
      apply,
      copies: pending.length,
      ...Object.fromEntries(
        ["upstream", "fork", "managed"].map((t) => [
          t,
          Object.values(all).filter((e) => e.type === t).length,
        ]),
      ),
    }),
  )
}

import { createHash } from "node:crypto"
import { cpSync, linkSync, mkdtempSync, readdirSync, renameSync, rmSync } from "node:fs"
import { basename, join } from "node:path"
import {
  backup,
  directory,
  entries,
  imported,
  inspect,
  lib,
  nameOf,
  read,
  registry,
  requireSafe,
  save,
  stat,
  tree,
  type Entry,
  type Entries,
} from "./catalog"

type Snapshot = Entry & { digest: string }

function checksum(manifest: Record<string, Snapshot>) {
  return createHash("sha256").update(JSON.stringify(manifest)).digest("hex")
}

function group(item: Snapshot) {
  requireSafe(item.type === "upstream" || item.type === "fork", "Invalid backup type")
  return item.type === "upstream" && item.digest === item.baseline ? "upstream" : "protected"
}

function copy(from: string, to: string, digest: string) {
  cpSync(from, to, {
    recursive: true,
    force: false,
    errorOnExist: true,
    filter: (path) => basename(path) !== ".DS_Store",
  })
  requireSafe(tree(to) === digest, "Copy verification failed: " + basename(to))
}

export function backupLibrary(apply: boolean) {
  requireSafe(
    stat(lib)?.isDirectory() && stat(registry)?.isFile() && stat(join(lib, "skills"))?.isDirectory(),
    "Missing or redirected local library",
  )
  const manifest: Record<string, Snapshot> = {}
  const all = entries()
  for (const name of readdirSync(join(lib, "skills"))) {
    if (name === ".DS_Store") continue
    requireSafe(Object.hasOwn(all, name) && all[name].type !== "managed", "Unregistered copy: " + name)
  }
  for (const [name, item] of Object.entries(all)) {
    if (item.type === "managed") continue
    const from = imported(name)
    const digest = tree(from)
    requireSafe(inspect(from) === name, "Name mismatch: " + name)
    manifest[name] = { ...item, digest }
  }
  const items = Object.entries(manifest)
  requireSafe(items.length, "No imported skills to back up")
  const protectedCount = items.filter(([, item]) => group(item) === "protected").length
  const path = apply ? backup("library") : undefined
  if (path) {
    for (const [name, item] of items) {
      const folder = directory(join(path, group(item)))
      copy(imported(name), join(folder, name), item.digest)
    }
    save(join(path, "manifest.json"), { skills: manifest, checksum: checksum(manifest) })
  }
  console.log(JSON.stringify({ apply, copies: items.length, protected: protectedCount, path }))
}

export function recoverLibrary(path: string, apply: boolean) {
  const target = join(lib, "skills")
  requireSafe(!stat(lib) || stat(lib)?.isDirectory(), "Invalid library directory")
  requireSafe(!stat(registry) && !stat(target), "Recovery requires a new library")
  const file = join(path, "manifest.json")
  requireSafe(stat(file)?.isFile(), "Missing backup manifest")
  const data = JSON.parse(read(file))
  const manifest: Record<string, Snapshot> = data.skills
  requireSafe(manifest && data.checksum === checksum(manifest), "Invalid backup checksum")
  const items = Object.entries(manifest)
  requireSafe(items.length && !Array.isArray(manifest), "Invalid backup manifest")
  const restored: Entries = {}
  for (const [name, item] of items) {
    const { digest, ...entry } = item
    const folder = join(path, group(item))
    const from = join(folder, nameOf(name))
    requireSafe(stat(folder)?.isDirectory() && tree(from) === digest, "Invalid backup: " + name)
    requireSafe(inspect(from) === name, "Name mismatch: " + name)
    restored[name] = entry
  }
  if (apply) {
    const stage = mkdtempSync(join(directory(lib), ".recover-"))
    const copies = join(stage, "skills")
    const index = join(stage, "registry.json")
    try {
      directory(copies)
      for (const [name, item] of items) copy(join(path, group(item), name), join(copies, name), item.digest)
      save(index, restored)
      requireSafe(!stat(target) && !stat(registry), "Library changed during recovery")
      renameSync(copies, target)
      try {
        linkSync(index, registry)
      } catch (error) {
        renameSync(target, copies)
        throw error
      }
    } finally {
      rmSync(stage, { recursive: true, force: true })
    }
  }
  console.log(JSON.stringify({ apply, copies: items.length }))
}

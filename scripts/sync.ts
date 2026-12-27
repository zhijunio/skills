import { execFileSync } from "node:child_process"
import { chmodSync, existsSync, mkdtempSync, renameSync, writeFileSync, rmSync } from "node:fs"
import { join, dirname } from "node:path"
import { tmpdir } from "node:os"
import {
  backup,
  entries,
  imported,
  inspect,
  nameOf,
  registry,
  requireSafe,
  save,
  tree,
  directory,
} from "./catalog"

function fetchRepo(source: string, dir: string) {
  requireSafe(/^[a-z0-9][\w.-]*\/[a-z0-9][\w.-]*$/i.test(source), "Invalid GitHub project")
  const git = (...args: string[]) =>
    execFileSync("git", ["-c", "core.hooksPath=/dev/null", "-c", "credential.helper=", ...args], {
      cwd: dir,
      timeout: 90000,
      maxBuffer: 64 * 1024 * 1024,
      stdio: ["ignore", "pipe", "pipe"],
      env: {
        PATH: process.env.PATH,
        HTTPS_PROXY: process.env.HTTPS_PROXY,
        https_proxy: process.env.https_proxy,
        NO_PROXY: process.env.NO_PROXY,
        GIT_TERMINAL_PROMPT: "0",
        GIT_CONFIG_NOSYSTEM: "1",
        GIT_CONFIG_GLOBAL: "/dev/null",
      },
    })
  git("init", "--bare", "-q")
  git("remote", "add", "origin", "https://github.com/" + source + ".git")
  git("fetch", "--quiet", "--no-tags", "--filter=blob:none", "--depth=1", "origin", "HEAD")
  return git
}
function extract(git: ReturnType<typeof fetchRepo>, hash: string, target: string) {
  const list = git("ls-tree", "-r", "-z", hash).toString().split("\0").filter(Boolean)
  for (const line of list) {
    const match = line.match(/^(100644|100755) blob ([a-f0-9]{40})\t(.+)$/)
    requireSafe(
      match && !match[3].split("/").some((s) => !s || s === "." || s === ".." || s.toLowerCase() === ".git"),
      "Unsupported path, link or submodule",
    )
    const path = join(target, match[3])
    directory(dirname(path))
    writeFileSync(path, git("cat-file", "blob", match[2]), { flag: "wx" })
    chmodSync(path, match[1] === "100755" ? 0o755 : 0o644)
  }
  requireSafe(tree(target) === hash, "Incomplete upstream tree")
}
export function sync(names: string[], apply: boolean) {
  const all = entries()
  const groups = new Map<string, string[]>()
  for (const n of new Set(names.length ? names : Object.keys(all))) {
    requireSafe(Object.hasOwn(all, nameOf(n)), "Unknown external skill: " + n)
    const item = all[n]
    if (!item.source || item.type === "managed") {
      if (names.length) console.log(n, "managed or no GitHub source")
      continue
    }
    if (!groups.has(item.source)) groups.set(item.source, [])
    groups.get(item.source)!.push(n)
  }
  let failed = 0,
    same = 0
  for (const [source, items] of groups) {
    const dir = mkdtempSync(join(tmpdir(), "skill-check-"))
    try {
      const git = fetchRepo(source, dir)
      const commit = git("rev-parse", "FETCH_HEAD").toString().trim()
      for (const n of items) {
        const item = all[n]
        try {
          const path = imported(n)
          const hash = git("rev-parse", "--verify", commit + ":" + (item.folder ?? ""))
            .toString()
            .trim()
          if (item.type !== "upstream" || tree(path) !== item.baseline) {
            console.log(n, "protected", item.version === commit ? "same revision" : "review upstream")
            continue
          }
          if (hash === item.baseline) {
            same++
            continue
          }
          if (!apply) {
            console.log(n, "update available", commit.slice(0, 10))
            continue
          }
          const dir = backup(n)
          const next = join(dir, "next")
          const old = join(dir, "previous")
          extract(git, hash, next)
          requireSafe(inspect(next) === n, "Upstream skill renamed")
          requireSafe(tree(path) === item.baseline, "Local files changed during sync")
          save(join(dir, "source.json"), item)
          renameSync(path, old)
          try {
            renameSync(next, path)
            all[n] = { ...item, version: commit, baseline: hash }
            save(registry, all)
          } catch (e) {
            all[n] = item
            if (!existsSync(next)) renameSync(path, next)
            renameSync(old, path)
            throw e
          }
          console.log(n, "updated", commit.slice(0, 10), "backup", dir)
        } catch {
          console.error(n, "failed, check upstream path, files and local state")
          failed++
        }
      }
    } catch {
      console.error(source, "GitHub fetch failed")
      failed++
    } finally {
      rmSync(dir, { recursive: true, force: true })
    }
  }
  console.log(JSON.stringify({ apply, unchanged: same, failed }))
  if (failed) process.exitCode = 1
}

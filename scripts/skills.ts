import { existsSync, readlinkSync, realpathSync, symlinkSync, unlinkSync } from "node:fs"
import { join, resolve } from "node:path"
import {
  scenarios,
  publicSkills,
  inventory,
  nameOf,
  inspect,
  entries,
  tree,
  imported,
  importInstalled,
  home,
  read,
  requireSafe,
  stat,
  directory,
  lib,
  globalRoot,
  save,
} from "./catalog"
import { sync } from "./sync"
import { backupLibrary, recoverLibrary } from "./library"
import { validateCatalog } from "./validate"

function detect(project: string) {
  const result = ["common"]
  const manifest = join(project, "package.json")
  const pkg = existsSync(manifest) ? JSON.parse(read(manifest)) : {}
  const deps = { ...pkg.dependencies, ...pkg.devDependencies }
  for (const [key, rule] of Object.entries<any>(scenarios)) {
    if (
      rule.files?.some((f: string) => existsSync(join(project, f))) ||
      rule.packages?.some((n: string) => Object.hasOwn(deps, n))
    )
      result.push(key)
  }
  if (project === join(home, "Documents/brain")) result.push("brain")
  if (result.includes("java")) {
    const build = scenarios.java.files
      .map((f: string) => join(project, f))
      .filter(existsSync)
      .map(read)
      .join("\n")
    if (
      /spring-boot-(?:starter-parent|dependencies)<\/artifactId>\s*<version>4\.|org\.springframework\.boot["']\s*\)?\s*version\s*["']4\.|<spring-boot\.version>4\./.test(
        build,
      )
    )
      result.push("spring-boot-4")
  }
  return result.includes("react") ? result.filter((key) => key !== "frontend") : result
}
function select(requests: string[], catalog: Map<string, string>) {
  const result = new Map<string, string>()
  const add = (key: string, chain: string[] = []) => {
    requireSafe(!chain.includes(key), "Scenario cycle: " + key)
    const rule = Object.hasOwn(scenarios, key) ? scenarios[key] : null
    if (rule && !key.startsWith("skill:")) {
      for (const parent of rule.extends ?? []) add(parent, [...chain, key])
      for (const id of rule.skills ?? []) add("skill:" + id, [...chain, key])
      return
    }
    const id = key.replace(/^skill:/, "")
    const path = catalog.get(id)
    requireSafe(path && existsSync(join(path, "SKILL.md")), "Unavailable skill or scenario: " + id)
    const name = nameOf(id.replace(/^external:/, ""))
    requireSafe(!result.has(name) || path === result.get(name), "Conflicting definitions of " + name)
    result.set(name, path)
  }
  requests.forEach((k) => add(k))
  return result
}
function activate(project: string, selected: Map<string, string>, apply: boolean) {
  const dir = join(project, ".agents/skills")
  for (const folder of [join(project, ".agents"), dir]) {
    requireSafe(!stat(folder) || stat(folder)?.isDirectory(), "Refusing redirected folder: " + folder)
  }
  const ledger = join(lib, "links.json")
  const records = existsSync(ledger) ? JSON.parse(read(ledger)) : {}
  const previous = records[project] ?? {}
  const desired: Record<string, string> = {}
  const changes: string[] = []
  for (const [name, target] of selected) {
    requireSafe(inspect(target) === name, "Name mismatch: " + name)
    const dest = join(dir, name)
    const global = join(globalRoot, name)
    if (stat(dest) && !Object.hasOwn(previous, name)) {
      requireSafe(realpathSync(dest) === realpathSync(target), "Existing project skill: " + name)
      continue
    }
    if (dir !== globalRoot && stat(global)) {
      requireSafe(realpathSync(global) === realpathSync(target), "Global name conflict: " + name)
      continue
    }
    desired[name] = target
  }
  const names = new Set([...Object.keys(previous), ...Object.keys(desired)])
  for (const name of names) {
    const p = join(dir, nameOf(name))
    if (stat(p)) {
      requireSafe(
        stat(p)?.isSymbolicLink() && readlinkSync(p) === previous[name],
        "Changed link or occupied path: " + p,
      )
      if (previous[name] === desired[name]) continue
    }
    if (stat(p) || desired[name]) changes.push(name)
  }
  console.log(JSON.stringify({ apply, project, changes, selected: [...selected.keys()] }))
  if (!apply || !changes.length) return
  directory(lib)
  directory(dir)
  const done: string[] = []
  try {
    for (const name of changes) {
      const p = join(dir, name)
      if (stat(p)) unlinkSync(p)
      done.push(name)
      if (desired[name]) symlinkSync(desired[name], p, "dir")
    }
    if (Object.keys(desired).length) records[project] = desired
    else delete records[project]
    save(ledger, records)
  } catch (e) {
    for (const name of done.reverse()) {
      const p = join(dir, name)
      if (stat(p)?.isSymbolicLink() && readlinkSync(p) === desired[name]) unlinkSync(p)
      if (previous[name] && !stat(p)) symlinkSync(previous[name], p, "dir")
    }
    throw e
  }
}
function main() {
  const [cmd, ...args] = process.argv.slice(2)
  const apply = args.includes("--apply")
  requireSafe(!apply || !args.includes("--dry-run"), "Choose one mode")
  const params = args.filter((a) => a !== "--apply" && a !== "--dry-run")
  const index = params.indexOf("--project")
  if (cmd === "backup" || cmd === "recover") {
    requireSafe(index < 0 && params.every((arg) => !arg.startsWith("-")), "Unexpected backup option")
    if (cmd === "backup") {
      requireSafe(!params.length, "Use backup [--apply]")
      return backupLibrary(apply)
    }
    requireSafe(params.length === 1 && params[0], "Use recover <backup-directory> [--apply]")
    return recoverLibrary(resolve(params[0]), apply)
  }
  let project = process.cwd()
  if (index >= 0) {
    requireSafe(params[index + 1], "Missing --project directory")
    project = realpathSync(resolve(params[index + 1]))
    params.splice(index, 2)
  }
  requireSafe(
    params.every((k) => !k.startsWith("-")),
    "Unknown option",
  )
  if (cmd === "import") return importInstalled(apply)
  if (cmd === "sync" || cmd === "check")
    return sync(
      params.map((n) => n.replace(/^external:/, "")),
      cmd === "sync" && apply,
    )
  const published = publicSkills()
  const catalog = inventory(published)
  if (cmd === "doctor" || cmd === "validate") {
    const errors = validateCatalog(published)
    for (const [id, path] of catalog) {
      try {
        if (inspect(path, published.has(id)) !== id.replace(/^external:/, "")) errors.push(id)
      } catch (err) {
        errors.push(id + ": " + (err as Error).message)
      }
    }
    const external = entries()
    for (const [n, e] of Object.entries(external)) {
      if (e.type === "upstream" && tree(imported(n)) !== e.baseline) console.warn("Protected local edit:", n)
    }
    for (const scene of Object.keys(scenarios)) {
      try {
        select([scene], catalog)
      } catch (err) {
        if (cmd === "doctor" || !(err as Error).message.startsWith("Unavailable skill")) errors.push(scene)
        console.warn(scene, (err as Error).message)
      }
    }
    console.log(
      JSON.stringify({
        catalog: catalog.size,
        external: Object.keys(external).length,
        scenarios: Object.keys(scenarios).length,
        errors,
      }),
    )
    requireSafe(!errors.length, "Check invalid skills")
    return
  }
  requireSafe(
    ["activate", "resolve", "restore"].includes(cmd),
    "Use import, check, sync, backup, recover, resolve, activate, restore, doctor or validate",
  )
  const scenes = (params.length ? params : ["auto"]).flatMap((k) => (k === "auto" ? detect(project) : [k]))
  const selected = cmd === "restore" ? new Map() : select(scenes, catalog)
  if (cmd === "resolve") {
    for (const [n, p] of selected) console.log(n + "\t" + join(p, "SKILL.md"))
    return
  }
  requireSafe(
    cmd !== "activate" || selected.size > 0,
    "No matching skills. Specify a task or use restore to remove managed links.",
  )
  activate(project, selected, apply)
}
try {
  main()
} catch (err) {
  console.error((err as Error).message)
  process.exitCode = 1
}

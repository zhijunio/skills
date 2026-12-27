import { existsSync } from "node:fs"
import { basename, dirname, join, relative, resolve, sep } from "node:path"
import { read, root } from "./catalog"

function checkLinks(dir: string, errors: string[]) {
  const docs = new Bun.Glob("**/*.md")
  for (const doc of docs.scanSync({ cwd: dir })) {
    if (doc !== "SKILL.md" && doc !== "README.md" && !doc.startsWith("references/")) continue
    const file = join(dir, doc)
    const check = (url: string) => {
      const [path] = url.split(/[?#]/)
      if (!path || path.startsWith("//") || /^[a-z][a-z0-9+.-]*:/i.test(path)) return ""
      let target: string
      try {
        target = resolve(dirname(file), decodeURIComponent(path))
      } catch {
        target = resolve(dirname(file), path)
      }
      if (!target.startsWith(dir + sep) || !existsSync(target))
        errors.push(relative(root, file) + " -> " + path)
      return ""
    }
    Bun.markdown.render(read(file), {
      link: (_, { href }) => check(href),
      image: (_, { src }) => check(src),
    })
  }
}

export function validateCatalog(skills: Map<string, string>) {
  const errors: string[] = []
  for (const dir of skills.values()) checkLinks(dir, errors)
  for (const doc of ["README.md", "README.zh-CN.md", "optional/README.md"]) {
    const file = join(root, doc)
    const optional = doc.startsWith("optional/")
    const folder = join(root, optional ? "optional" : "skills")
    const expected = new Map<string, string>()
    const counts = new Map<string, number>()
    for (const [name, dir] of skills) {
      if (dirname(dirname(dir)) !== folder) continue
      const category = basename(dirname(dir))
      const guide = join(dir, "README.md")
      if (!existsSync(guide)) errors.push("Missing " + relative(root, guide))
      expected.set(name, relative(dirname(file), guide).split(sep).join("/"))
      counts.set(category, (counts.get(category) ?? 0) + 1)
    }
    const text = read(file)
    const total = expected.size
    if (!optional) {
      const links = [...text.matchAll(/\[(\d+) (?:optional skills|个可选技能)\]\(optional\/README\.md\)/g)]
      if (
        links.length !== 1 ||
        Number(links[0][1]) !== skills.size - total ||
        text.split("](optional/README.md)").length !== 2
      )
        errors.push(doc + ": incorrect optional catalog link or count")
    }
    if (
      !optional &&
      (!text.includes("skills-" + total + "-") ||
        !text.includes("coverage-" + total + "%2F" + total + "-") ||
        !text.includes("categories-" + counts.size + "-"))
    )
      errors.push(doc + ": stale badges")
    for (const [, name, path] of text.matchAll(/^\| \[`([^`]+)`\]\(([^)]+)\)/gm)) {
      if (expected.get(name) !== path) errors.push(doc + ": incorrect or duplicate entry " + name)
      expected.delete(name)
    }
    for (const [, category, count] of text.matchAll(/^\| \[.+?\]\(#([\w-]+)\) \| (\d+) \|/gm)) {
      if (counts.get(category) !== Number(count)) errors.push(doc + ": incorrect count for " + category)
      counts.delete(category)
    }
    for (const missing of [...expected.keys(), ...counts.keys()]) errors.push(doc + ": missing " + missing)
  }
  return errors
}

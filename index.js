import { readdir, readFile } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("./plugins/team-skills/skills/", import.meta.url));

async function loadSkills() {
  const skills = [];
  for (const entry of await readdir(root, { withFileTypes: true })) {
    if (!entry.isDirectory() || entry.name.startsWith(".")) continue;
    const path = join(root, entry.name, "SKILL.md");
    // Compatibility resources ship without a SKILL.md.
    let source;
    try {
      source = await readFile(path, "utf8");
    } catch (error) {
      if (error.code === "ENOENT") continue;
      throw error;
    }
    const header = /^---\r?\n([\s\S]*?)\r?\n---\r?\n/.exec(source);
    if (!header) throw new Error(`Missing skill frontmatter in ${path}`);
    const meta = Bun.YAML.parse(header[1]);
    skills.push({
      id: entry.name,
      name: meta.name,
      description: meta.description,
      path,
      content: source.slice(header[0].length),
      autoinvoke: meta.metadata?.["opencode/autoinvoke"] ?? !meta["disable-model-invocation"],
    });
  }
  return skills;
}

export default {
  id: "team-skills",
  async setup(ctx) {
    const skills = await loadSkills();
    await ctx.skill.transform((draft) => {
      for (const skill of skills) draft.add(skill);
    });
  },
};

import { describe, expect, test } from "bun:test";
import { readFileSync } from "node:fs";
import { join } from "node:path";

const root = import.meta.dir;

function read(path: string): string {
  return readFileSync(join(root, path), "utf8");
}

function json(path: string): Record<string, unknown> {
  return JSON.parse(read(path)) as Record<string, unknown>;
}

describe("ActVox Cursor plugin", () => {
  test("manifest names the plugin and asks for no key", () => {
    const manifest = json(".cursor-plugin/plugin.json");
    expect(manifest.name).toBe("actvox");
    expect(manifest.logo).toBe("assets/logo.png");
    // A variable makes Cursor ask for a value at the install. The sign-in needs none.
    expect(manifest).not.toHaveProperty("variables");
  });

  test("mcp.json leaves the sign-in to OAuth: the hosted server, its version header and nothing else", () => {
    const mcp = json("mcp.json") as {
      mcpServers: Record<string, { url: string; headers: Record<string, string> }>;
    };
    expect(Object.keys(mcp.mcpServers)).toEqual(["actvox"]);
    const server = mcp.mcpServers.actvox;
    expect(server?.url).toBe("https://api.actvox.com/mcp");
    // Cursor starts no browser sign-in for a server that already sends `Authorization`.
    const { version } = json(".cursor-plugin/plugin.json") as { version: string };
    expect(server?.headers).toEqual({ "X-ActVox-Client": `actvox-plugin-cursor/${version}` });
    // A placeholder needs a declared variable, and the manifest declares none.
    expect(JSON.stringify(mcp)).not.toContain("${");
  });

  test("a missing sign-in leads to Connect in the skill and in the command, never to an API key", () => {
    // The step that calls `doctor` is where an agent meets the missing sign-in.
    const doctorStep = (path: string) => /^1\. Call .*`doctor`.*$/m.exec(read(path))?.[0] ?? "";
    for (const path of ["skills/actvox/SKILL.md", "commands/actvox.md"]) {
      expect(doctorStep(path)).toMatch(/press \*\*Connect\*\*, and sign in\. Then stop\./);
      expect(read(path)).not.toContain("ACTVOX_API_KEY");
    }
  });

  test("the skill asks for an update only when the plugin is outdated", () => {
    const update = read("skills/actvox/SKILL.md").split(/(?<=\.) /).filter((sentence) => sentence.includes("`plugin.upgrade`"));
    expect(update).toHaveLength(1);
    expect(update[0]).toMatch(/^If the plugin is outdated, then /);
  });

  test("the install link in the README opens the hosted server with no header", () => {
    const link = /cursor:\/\/anysphere\.cursor-deeplink\/mcp\/install\?name=ActVox&config=([A-Za-z0-9+/=]+)/.exec(read("README.md"));
    expect(JSON.parse(atob(link![1]!))).toEqual({ url: "https://api.actvox.com/mcp" });
  });

  test("the package contains no API key", () => {
    for (const path of [".cursor-plugin/plugin.json", "mcp.json", "README.md", "skills/actvox/SKILL.md", "commands/actvox.md"]) {
      expect(read(path)).not.toMatch(/ratx_v1_/);
    }
  });

  test("logo is a square PNG with a background", () => {
    const png = readFileSync(join(root, "assets/logo.png"));
    expect(png.subarray(0, 8)).toEqual(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
    expect(png.readUInt32BE(16)).toBe(512);
    expect(png.readUInt32BE(20)).toBe(512);
    expect(png[25]).toBe(2);
  });

  test("skill and command name themselves for discovery", () => {
    expect(read("skills/actvox/SKILL.md")).toMatch(/^---\nname: actvox\n/);
    expect(read("commands/actvox.md")).toMatch(/^---\nname: actvox\n/);
  });
});

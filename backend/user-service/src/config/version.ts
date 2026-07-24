import { readFileSync } from "node:fs";

const versionFileUrl = new URL("../../VERSION.md", import.meta.url);
const versionDocument = readFileSync(versionFileUrl, "utf8");
const versionMatch = /^# Version ([0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?)$/m.exec(
  versionDocument,
);

if (!versionMatch?.[1]) {
  throw new Error(
    "VERSION.md must begin with a semantic version heading such as '# Version 1.2.3'.",
  );
}

export const serviceVersion = versionMatch[1];

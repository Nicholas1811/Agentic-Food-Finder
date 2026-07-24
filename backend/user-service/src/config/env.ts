import "dotenv/config";

const nodeEnvironments = ["development", "test", "production"] as const;
type NodeEnvironment = (typeof nodeEnvironments)[number];

function parsePort(value: string | undefined): number {
  const port = Number(value ?? 3001);

  if (!Number.isInteger(port) || port < 1 || port > 65_535) {
    throw new Error("PORT must be an integer between 1 and 65535.");
  }

  return port;
}

function parseNodeEnvironment(value: string | undefined): NodeEnvironment {
  const candidate = value ?? "development";

  if (!nodeEnvironments.includes(candidate as NodeEnvironment)) {
    throw new Error(
      `NODE_ENV must be one of: ${nodeEnvironments.join(", ")}.`,
    );
  }

  return candidate as NodeEnvironment;
}

export const env = Object.freeze({
  nodeEnv: parseNodeEnvironment(process.env["NODE_ENV"]),
  host: process.env["HOST"] ?? "0.0.0.0",
  port: parsePort(process.env["PORT"]),
  corsOrigin: process.env["CORS_ORIGIN"] ?? "*",

  // Intentionally optional until the persistence layer is connected.
  databaseUrl: process.env["DATABASE_URL"],
});

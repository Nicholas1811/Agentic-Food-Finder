import type { Server } from "node:http";

import { createApp } from "./app.js";
import { createApplicationDependencies } from "./config/dependencies.js";
import { env } from "./config/env.js";
import { serviceVersion } from "./config/version.js";

const dependencies = createApplicationDependencies();
const app = createApp(dependencies);

const server: Server = app.listen(env.port, env.host, () => {
  console.log(
    `[user-service@${serviceVersion}] listening on http://${env.host}:${env.port} (${env.nodeEnv})`,
  );
});

function shutDown(signal: NodeJS.Signals): void {
  console.log(`[user-service] received ${signal}; shutting down`);

  server.close((error) => {
    if (error) {
      console.error("[user-service] shutdown failed", error);
      process.exitCode = 1;
    }

    // Disconnect the ORM client here after the persistence layer is connected.
    process.exit();
  });
}

process.once("SIGINT", shutDown);
process.once("SIGTERM", shutDown);

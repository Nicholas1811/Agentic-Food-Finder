import cors from "cors";
import express, { type Express } from "express";

import type { ApplicationDependencies } from "./config/dependencies.js";
import { env } from "./config/env.js";
import { serviceVersion } from "./config/version.js";
import { createErrorHandler } from "./middlewares/error.middleware.js";
import { notFoundHandler } from "./middlewares/not-found.middleware.js";
import { createApiRouter } from "./routes/index.js";
import { createUserRouter } from "./routes/user.routes.js";

export function createApp({
  userService,
  errorTranslators,
}: ApplicationDependencies): Express {
  const app = express();

  app.disable("x-powered-by");
  app.use(
    cors({
      origin: env.corsOrigin,
    }),
  );
  app.use(express.json({ limit: "1mb" }));
  app.use(express.urlencoded({ extended: true }));

  app.get("/health", (_request, response) => {
    response.status(200).json({
      status: "ok",
      service: "user-service",
      version: serviceVersion,
      timestamp: new Date().toISOString(),
    });
  });

  app.get("/ready", (_request, response) => {
    // Add database/dependency checks here after the ORM is connected.
    response.status(200).json({
      status: "ready",
      service: "user-service",
      version: serviceVersion,
    });
  });

  app.get("/version", (_request, response) => {
    response.status(200).json({
      service: "user-service",
      version: serviceVersion,
    });
  });

  app.use("/user", createUserRouter(userService));
  app.use("/api/v1", createApiRouter(userService));

  app.use(notFoundHandler);
  app.use(createErrorHandler(errorTranslators));

  return app;
}

import { Router } from "express";

import type { UserServicePort } from "../services/user.service.port.js";
import { createUserRouter } from "./user.routes.js";

export function createApiRouter(userService: UserServicePort): Router {
  const apiRouter = Router();

  apiRouter.use("/users", createUserRouter(userService));

  return apiRouter;
}

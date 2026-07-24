import { Router } from "express";

import { UserController } from "../controllers/user.controller.js";
import type { UserServicePort } from "../services/user.service.port.js";

export function createUserRouter(userService: UserServicePort): Router {
  const router = Router();
  const controller = new UserController(userService);

  router.post("/", controller.createUser);
  router.get("/:id", controller.getUser);
  router.patch("/:id", controller.updateUser);
  router.delete("/:id", controller.deleteUser);

  return router;
}

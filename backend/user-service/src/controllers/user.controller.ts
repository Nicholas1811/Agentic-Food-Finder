import type { RequestHandler } from "express";

import {
  createUserSchema,
  updateUserSchema,
  userIdSchema,
} from "../schemas/user.schema.js";
import type { UserServicePort } from "../services/user.service.port.js";

export class UserController {
  public constructor(private readonly userService: UserServicePort) {}

  public readonly createUser: RequestHandler = async (request, response) => {
    const input = createUserSchema.parse(request.body);
    const user = await this.userService.createUser(input);

    response.status(201).json({ data: user });
  };

  public readonly getUser: RequestHandler = async (request, response) => {
    const id = userIdSchema.parse(request.params["id"]);
    const user = await this.userService.getUserById(id);

    response.status(200).json({ data: user });
  };

  public readonly updateUser: RequestHandler = async (request, response) => {
    const id = userIdSchema.parse(request.params["id"]);
    const input = updateUserSchema.parse(request.body);
    const user = await this.userService.updateUser(id, input);

    response.status(200).json({ data: user });
  };

  public readonly deleteUser: RequestHandler = async (request, response) => {
    const id = userIdSchema.parse(request.params["id"]);
    await this.userService.deleteUser(id);

    response.status(204).send();
  };
}

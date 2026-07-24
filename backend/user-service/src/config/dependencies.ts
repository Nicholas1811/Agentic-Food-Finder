import { prisma } from "../db/client.js";
import { createDefaultErrorTranslators } from "../errors/default-error-translators.js";
import type { ErrorTranslator } from "../errors/error-translator.js";
import { PrismaUserRepository } from "../repositories/user.repository.js";
import { UserService } from "../services/user.service.js";
import type { UserServicePort } from "../services/user.service.port.js";

export interface ApplicationDependencies {
  userService: UserServicePort;
  errorTranslators: readonly ErrorTranslator[];
}

export function createApplicationDependencies(): ApplicationDependencies {
  const userRepository = new PrismaUserRepository(prisma);
  const userService = new UserService(userRepository);

  return {
    userService,
    errorTranslators: createDefaultErrorTranslators(),
  };
}

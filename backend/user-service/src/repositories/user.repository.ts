import type { PrismaClient } from "../generated/prisma/client.js";
import type {
  SignUpDTO,
  UpdateUserDTO,
} from "../types/user.types.js";
import type { UserRepositoryPort } from "./user.repository.port.js";

type UserPrismaClient = Pick<PrismaClient, "users">;

export class PrismaUserRepository implements UserRepositoryPort {
  public constructor(private readonly client: UserPrismaClient) {}

  public createUser(signUpData: SignUpDTO) {
    return this.client.users.create({ data: signUpData });
  }

  public getUserById(id: string) {
    return this.client.users.findUniqueOrThrow({ where: { id } });
  }

  public updateUser(id: string, updateData: UpdateUserDTO) {
    const data: { email?: string; username?: string } = {};

    if (updateData.email !== undefined) {
      data.email = updateData.email;
    }

    if (updateData.username !== undefined) {
      data.username = updateData.username;
    }

    return this.client.users.update({
      where: { id },
      data,
    });
  }

  public deleteUser(id: string) {
    return this.client.users.delete({ where: { id } });
  }
}

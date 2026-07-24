import assert from "node:assert/strict";
import test from "node:test";

import { UserService } from "../src/services/user.service.js";
import type { UserRepositoryPort } from "../src/repositories/user.repository.port.js";
import type {
  UpdateUserDTO,
  UserProfileDTO,
} from "../src/types/user.types.js";

const userId = "7bd20a9f-6e1a-4ad8-96dc-2fdb8a571ddb";
const user: UserProfileDTO = {
  id: userId,
  username: "hawkerfan",
  email: "fan@example.com",
  date_joined: null,
  last_logged_in: null,
};

test("UserService delegates typed CRUD operations to its repository", async () => {
  const calls: string[] = [];
  const repository: UserRepositoryPort = {
    async createUser(data) {
      calls.push(`create:${data.username}`);
      return user;
    },
    async getUserById(id) {
      calls.push(`get:${id}`);
      return user;
    },
    async updateUser(id, data: UpdateUserDTO) {
      calls.push(`update:${id}:${data.username ?? ""}`);
      return user;
    },
    async deleteUser(id) {
      calls.push(`delete:${id}`);
      return user;
    },
  };
  const service = new UserService(repository);

  assert.equal(
    await service.createUser({
      username: "hawkerfan",
      email: "fan@example.com",
    }),
    user,
  );
  assert.equal(await service.getUserById(userId), user);
  assert.equal(
    await service.updateUser(userId, { username: "newname" }),
    user,
  );
  assert.equal(await service.deleteUser(userId), user);
  assert.deepEqual(calls, [
    "create:hawkerfan",
    `get:${userId}`,
    `update:${userId}:newname`,
    `delete:${userId}`,
  ]);
});

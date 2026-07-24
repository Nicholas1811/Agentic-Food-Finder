import assert from "node:assert/strict";
import type { AddressInfo } from "node:net";
import { once } from "node:events";
import test from "node:test";

import express from "express";

import { createDefaultErrorTranslators } from "../src/errors/default-error-translators.js";
import { Prisma } from "../src/generated/prisma/client.js";
import { createErrorHandler } from "../src/middlewares/error.middleware.js";
import { createUserRouter } from "../src/routes/user.routes.js";
import type { UserServicePort } from "../src/services/user.service.port.js";
import type { UserProfileDTO } from "../src/types/user.types.js";

const userId = "7bd20a9f-6e1a-4ad8-96dc-2fdb8a571ddb";
const user: UserProfileDTO = {
  id: userId,
  username: "hawkerfan",
  email: "fan@example.com",
  date_joined: new Date("2026-01-01T00:00:00.000Z"),
  last_logged_in: null,
};

function prismaError(
  code: string,
  meta?: Record<string, unknown>,
): Prisma.PrismaClientKnownRequestError {
  return new Prisma.PrismaClientKnownRequestError(
    "Database operation failed",
    {
      code,
      clientVersion: "7.9.0",
      ...(meta ? { meta } : {}),
    },
  );
}

function fakeService(
  overrides: Partial<UserServicePort> = {},
): UserServicePort {
  return {
    async createUser() {
      return user;
    },
    async getUserById() {
      return user;
    },
    async updateUser() {
      return user;
    },
    async deleteUser() {
      return user;
    },
    ...overrides,
  };
}

async function withUserApi(
  service: UserServicePort,
  run: (baseUrl: string) => Promise<void>,
): Promise<void> {
  const app = express();
  app.use(express.json());
  app.use("/user", createUserRouter(service));
  app.use(createErrorHandler(createDefaultErrorTranslators()));

  const server = app.listen(0, "127.0.0.1");
  await once(server, "listening");

  const address = server.address() as AddressInfo;

  try {
    await run(`http://127.0.0.1:${address.port}`);
  } finally {
    await new Promise<void>((resolve, reject) => {
      server.close((error) => {
        if (error) {
          reject(error);
          return;
        }

        resolve();
      });
    });
  }
}

test("POST /user creates a user and returns 201", async () => {
  let receivedInput: unknown;
  const service = fakeService({
    async createUser(input) {
      receivedInput = input;
      return user;
    },
  });

  await withUserApi(service, async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({
        email: "fan@example.com",
        username: "hawkerfan",
      }),
    });

    assert.equal(response.status, 201);
    assert.deepEqual(receivedInput, {
      email: "fan@example.com",
      username: "hawkerfan",
    });
  });
});

test("POST /user rejects an invalid email with 400", async () => {
  await withUserApi(fakeService(), async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({
        email: "not-an-email",
        username: "hawkerfan",
      }),
    });
    const body = (await response.json()) as {
      error: { code: string };
    };

    assert.equal(response.status, 400);
    assert.equal(body.error.code, "VALIDATION_ERROR");
  });
});

test("POST /user requires both email and username", async () => {
  await withUserApi(fakeService(), async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ email: "fan@example.com" }),
    });

    assert.equal(response.status, 400);
  });
});

test("POST /user returns the custom username uniqueness error", async () => {
  const service = fakeService({
    async createUser() {
      throw prismaError("P2002", { target: ["username"] });
    },
  });

  await withUserApi(service, async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({
        email: "fan@example.com",
        username: "hawkerfan",
      }),
    });
    const body = (await response.json()) as {
      error: { code: string };
    };

    assert.equal(response.status, 400);
    assert.equal(body.error.code, "USERNAME_NOT_UNIQUE");
  });
});

test("GET /user/:id returns the user with 200", async () => {
  await withUserApi(fakeService(), async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user/${userId}`);
    const body = (await response.json()) as {
      data: UserProfileDTO;
    };

    assert.equal(response.status, 200);
    assert.equal(body.data.id, userId);
    assert.equal(body.data.username, "hawkerfan");
  });
});

test("PATCH /user/:id accepts a non-empty partial update", async () => {
  let receivedUpdate: unknown;
  const service = fakeService({
    async updateUser(_id, input) {
      receivedUpdate = input;
      return { ...user, username: input.username ?? user.username };
    },
  });

  await withUserApi(service, async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user/${userId}`, {
      method: "PATCH",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ username: "newname" }),
    });

    assert.equal(response.status, 200);
    assert.deepEqual(receivedUpdate, { username: "newname" });
  });
});

test("PATCH /user/:id rejects an empty update with 400", async () => {
  await withUserApi(fakeService(), async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user/${userId}`, {
      method: "PATCH",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({}),
    });

    assert.equal(response.status, 400);
  });
});

test("PATCH /user/:id rejects an invalid email with 400", async () => {
  await withUserApi(fakeService(), async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user/${userId}`, {
      method: "PATCH",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ email: "invalid" }),
    });

    assert.equal(response.status, 400);
  });
});

test("PATCH /user/:id returns the custom username uniqueness error", async () => {
  const service = fakeService({
    async updateUser() {
      throw prismaError("P2002", { target: ["username"] });
    },
  });

  await withUserApi(service, async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user/${userId}`, {
      method: "PATCH",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ username: "existing" }),
    });
    const body = (await response.json()) as {
      error: { code: string };
    };

    assert.equal(response.status, 400);
    assert.equal(body.error.code, "USERNAME_NOT_UNIQUE");
  });
});

test("DELETE /user/:id returns 204", async () => {
  await withUserApi(fakeService(), async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user/${userId}`, {
      method: "DELETE",
    });

    assert.equal(response.status, 204);
    assert.equal(await response.text(), "");
  });
});

test("DELETE /user/:id returns 404 when the user does not exist", async () => {
  const service = fakeService({
    async deleteUser() {
      throw prismaError("P2025", { modelName: "users" });
    },
  });

  await withUserApi(service, async (baseUrl) => {
    const response = await fetch(`${baseUrl}/user/${userId}`, {
      method: "DELETE",
    });
    const body = (await response.json()) as {
      error: { code: string };
    };

    assert.equal(response.status, 404);
    assert.equal(body.error.code, "USER_NOT_FOUND");
  });
});

import { z } from "zod";

const userFieldsSchema = z
  .object({
    email: z.string().trim().email().max(255),
    username: z.string().trim().min(1).max(50),
  })
  .strict();

export const createUserSchema = userFieldsSchema;

export const updateUserSchema = userFieldsSchema.partial().refine(
  (data) => data.email !== undefined || data.username !== undefined,
  {
    message: "At least one of email or username must be provided.",
  },
);

export const userIdSchema = z.uuid();

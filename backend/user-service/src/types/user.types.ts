import type { z } from "zod";

import type {
  createUserSchema,
  updateUserSchema,
} from "../schemas/user.schema.js";

export type SignUpDTO = z.infer<typeof createUserSchema>;
export type UpdateUserDTO = z.infer<typeof updateUserSchema>;

export type UserProfileDTO = {
  id: string;
  username: string;
  email: string;
  date_joined: Date | null;
  last_logged_in: Date | null;
};

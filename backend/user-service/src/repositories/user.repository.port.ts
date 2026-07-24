import type {
  SignUpDTO,
  UpdateUserDTO,
  UserProfileDTO,
} from "../types/user.types.js";

export interface UserRepositoryPort {
  createUser(data: SignUpDTO): Promise<UserProfileDTO>;
  getUserById(id: string): Promise<UserProfileDTO>;
  updateUser(id: string, data: UpdateUserDTO): Promise<UserProfileDTO>;
  deleteUser(id: string): Promise<UserProfileDTO>;
}

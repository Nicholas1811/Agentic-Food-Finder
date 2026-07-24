import type { UserRepositoryPort } from "../repositories/user.repository.port.js";
import type {
  SignUpDTO,
  UpdateUserDTO,
} from "../types/user.types.js";
import type { UserServicePort } from "./user.service.port.js";

export class UserService implements UserServicePort {
  public constructor(
    private readonly userRepository: UserRepositoryPort,
  ) {}

  public createUser(signUpData: SignUpDTO) {
    return this.userRepository.createUser(signUpData);
  }

  public getUserById(id: string) {
    return this.userRepository.getUserById(id);
  }

  public updateUser(id: string, updateData: UpdateUserDTO) {
    return this.userRepository.updateUser(id, updateData);
  }

  public deleteUser(id: string) {
    return this.userRepository.deleteUser(id);
  }
}

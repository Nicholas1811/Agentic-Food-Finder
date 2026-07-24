import { Prisma } from "../generated/prisma/client.js";
import type {
  ErrorTranslator,
  TranslatedError,
} from "./error-translator.js";

const supportedCodes = new Set(["P2002", "P2025"]);

export class PrismaErrorTranslator implements ErrorTranslator {
  public supports(error: unknown): boolean {
    return (
      error instanceof Prisma.PrismaClientKnownRequestError &&
      supportedCodes.has(error.code)
    );
  }

  public translate(error: unknown): TranslatedError {
    if (!(error instanceof Prisma.PrismaClientKnownRequestError)) {
      throw new TypeError(
        "PrismaErrorTranslator received an unsupported error.",
      );
    }

    if (error.code === "P2025") {
      return {
        statusCode: 404,
        body: {
          error: {
            code: "USER_NOT_FOUND",
            message: "User not found",
          },
        },
      };
    }

    const fields = this.getUniqueFields(error);
    const isUsernameConflict = fields.includes("username");
    const isEmailConflict = fields.includes("email");

    return {
      statusCode: 400,
      body: {
        error: {
          code: isUsernameConflict
            ? "USERNAME_NOT_UNIQUE"
            : isEmailConflict
              ? "EMAIL_NOT_UNIQUE"
              : "DUPLICATE_VALUE",
          message: isUsernameConflict
            ? "Username is already in use."
            : isEmailConflict
              ? "Email is already in use."
              : "A unique value is already in use.",
        },
      },
    };
  }

  private getUniqueFields(
    error: Prisma.PrismaClientKnownRequestError,
  ): string[] {
    const target = error.meta?.["target"];

    if (Array.isArray(target)) {
      return target.map(String);
    }

    return typeof target === "string" ? [target] : [];
  }
}

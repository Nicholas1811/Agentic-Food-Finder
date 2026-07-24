import { AppError } from "../utils/app-error.js";
import type {
  ErrorTranslator,
  TranslatedError,
} from "./error-translator.js";

export class AppErrorTranslator implements ErrorTranslator {
  public supports(error: unknown): boolean {
    return error instanceof AppError;
  }

  public translate(error: unknown): TranslatedError {
    if (!(error instanceof AppError)) {
      throw new TypeError("AppErrorTranslator received an unsupported error.");
    }

    return {
      statusCode: error.statusCode,
      body: {
        error: {
          code: error.code ?? "APPLICATION_ERROR",
          message: error.message,
        },
      },
    };
  }
}

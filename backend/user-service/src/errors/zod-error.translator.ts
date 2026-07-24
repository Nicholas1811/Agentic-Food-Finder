import { ZodError } from "zod";

import type {
  ErrorTranslator,
  TranslatedError,
} from "./error-translator.js";

export class ZodErrorTranslator implements ErrorTranslator {
  public supports(error: unknown): boolean {
    return error instanceof ZodError;
  }

  public translate(error: unknown): TranslatedError {
    if (!(error instanceof ZodError)) {
      throw new TypeError("ZodErrorTranslator received an unsupported error.");
    }

    return {
      statusCode: 400,
      body: {
        error: {
          code: "VALIDATION_ERROR",
          message: "Invalid request data",
          issues: error.issues.map((issue) => ({
            path: issue.path.join("."),
            message: issue.message,
          })),
        },
      },
    };
  }
}

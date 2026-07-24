import type { ErrorRequestHandler } from "express";

import type { ErrorTranslator } from "../errors/error-translator.js";

export function createErrorHandler(
  translators: readonly ErrorTranslator[],
): ErrorRequestHandler {
  return (error: unknown, _request, response, _next) => {
    const translator = translators.find((candidate) =>
      candidate.supports(error),
    );

    if (translator) {
      const translated = translator.translate(error);
      response.status(translated.statusCode).json(translated.body);
      return;
    }

    console.error("[user-service] unhandled request error", error);

    response.status(500).json({
      error: {
        code: "INTERNAL_SERVER_ERROR",
        message: "Internal server error",
      },
    });
  };
}

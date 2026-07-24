import { AppErrorTranslator } from "./app-error.translator.js";
import type { ErrorTranslator } from "./error-translator.js";
import { PrismaErrorTranslator } from "./prisma-error.translator.js";
import { ZodErrorTranslator } from "./zod-error.translator.js";

export function createDefaultErrorTranslators(): readonly ErrorTranslator[] {
  return [
    new ZodErrorTranslator(),
    new PrismaErrorTranslator(),
    new AppErrorTranslator(),
  ];
}

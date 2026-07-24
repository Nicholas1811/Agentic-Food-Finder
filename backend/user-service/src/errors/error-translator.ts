export type ValidationIssue = {
  path: string;
  message: string;
};

export type ErrorResponseBody = {
  error: {
    code: string;
    message: string;
    issues?: ValidationIssue[];
  };
};

export type TranslatedError = {
  statusCode: number;
  body: ErrorResponseBody;
};

export interface ErrorTranslator {
  supports(error: unknown): boolean;
  translate(error: unknown): TranslatedError;
}

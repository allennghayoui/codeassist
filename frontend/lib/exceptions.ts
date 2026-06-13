export class UnauthorizedError extends Error {
    constructor(message: string = "You do not have access rights to this page.") {
        super(message);
        Object.setPrototypeOf(this, UnauthorizedError.prototype);
        this.name = "UnauthorizedError";
    }
}


export class PasswordResetRequired extends Error {
    constructor(message: string = "Password reset required.") {
        super(message);
        Object.setPrototypeOf(this, PasswordResetRequired.prototype);
        this.name = "PasswordResetRequired";
    }
}
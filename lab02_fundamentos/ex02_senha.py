def validar_senha(senha: str) -> tuple[bool, str]:
    if not senha or not senha.strip():
        return (False, "Senha vazia.")
    if len(senha) < 6 or len(senha) > 20:
        return (False, "Senha deve ter entre 6 e 20 caracteres.")
    if not any(c.isdigit() for c in senha):
        return (False, "Senha deve conter pelo menos um número.")
    return (True, "Senha válida.")

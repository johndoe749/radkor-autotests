# Only symbolic data in pytest parameters; credentials resolved at runtime.
CASES = [
("TC-A-01", "email", "valid", "success"),
("TC-A-13", "username", "valid", "success"),
("TC-A-02", "email", "empty_user", r"имя|логин|email|обязательн"),
("TC-A-03", "email", "empty_password", r"парол"),
("TC-A-04", "email", "bad_format", r"невер|неизвест|недейств|ошиб|не зарегистр|invalid|unknown"),
("TC-A-05", "email", "wrong_password", r"парол|password"),
("TC-A-06", "email", "unknown", r"неизвест|не зарегистр|невер|не найден|unknown|invalid"),
]

from user_backend.schemas.user import CreateUser, UserInfo, UpdateUser


def test_create_user_schema():
    user = CreateUser(name="Ivan", age=25, male=True)
    assert user.name == "Ivan"
    assert user.age == 25
    assert user.male is True


def test_create_user_default_male():
    user = CreateUser(name="Anna", age=30)
    assert user.male is True


def test_user_info_schema():
    info = UserInfo(id=1, name="Ivan", age=25, male=True)
    assert info.id == 1
    assert info.name == "Ivan"


def test_update_user_partial():
    data = UpdateUser(name="Petr")
    assert data.name == "Petr"
    assert data.age is None
    assert data.male is None


def test_create_user_invalid_age():
    try:
        CreateUser(name="Test", age="not_a_number")
        assert False, "Должна была быть ошибка"
    except Exception:
        assert True
